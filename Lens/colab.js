// Serialized by chrome.scripting into the Colab page. No extension APIs here.
async function colabOperation(mark, expected, replacement, identity) {
  if (location.origin !== "https://colab.research.google.com")
    return { error: "Wrong site" };
  const find = (root, sel) => {
    const found = [...root.querySelectorAll(sel)];
    for (const node of root.querySelectorAll("*"))
      if (node.shadowRoot) found.push(...find(node.shadowRoot, sel));
    return found;
  };
  const targets = find(document, '[data-lens-text="' + mark + '"]');
  const cell = targets[0];
  if (
    targets.length !== 1 ||
    !cell.matches(
      '.text_cell,.text-cell,.markdown-cell,colab-text-cell,[data-cell-type="markdown"]',
    ) ||
    cell.closest('.code_cell,.code-cell,[data-cell-type="code"]')
  )
    return { error: "Text cell no longer available" };
  const key = () =>
    [
      location.pathname,
      cell.id,
      cell.dataset.cellId || "",
      cell.getAttribute("cell-id") || "",
    ].join("|");
  if (identity && key() !== identity)
    return { error: "Notebook or cell changed" };
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const inside = (node) => {
    while (node) {
      if (cell.contains(node)) return true;
      node = node.getRootNode()?.host;
    }
    return false;
  };
  const get = () => {
    const api = window.monaco?.editor;
    const candidates = [];
    for (const editor of api?.getEditors?.() || []) {
      const node = editor.getDomNode(),
        model = editor.getModel();
      if (!node || !inside(node) || !model || !node.getClientRects().length)
        continue;
      if (
        editor.getOption(api.EditorOption.readOnly) ||
        !["markdown", "plaintext", "md"].includes(model.getLanguageId())
      )
        continue;
      candidates.push({
        type: "Monaco",
        obj: model,
        read: () => model.getValue(),
        write: (value) => {
          editor.pushUndoStop();
          const ok = editor.executeEdits("lens", [
            {
              range: model.getFullModelRange(),
              text: value,
              forceMoveMarkers: true,
            },
          ]);
          editor.pushUndoStop();
          if (!ok) throw Error("Editor rejected change");
        },
      });
    }
    for (const node of find(cell, ".CodeMirror,.cm-content,textarea")) {
      if (
        !node.getClientRects().length ||
        node.closest(".code_cell,.code-cell,[data-cell-type=code]")
      )
        continue;
      const cm = node.CodeMirror;
      if (cm && !cm.getOption("readOnly")) {
        candidates.push({
          type: "CodeMirror",
          obj: cm,
          read: () => cm.getValue(),
          write: (v) =>
            cm.replaceRange(
              v,
              { line: cm.firstLine(), ch: 0 },
              { line: cm.lastLine(), ch: cm.getLine(cm.lastLine()).length },
              "lens",
            ),
        });
      } else if (node.matches(".cm-content") && node.isContentEditable) {
        const view = node.cmView?.view;
        if (view && view.contentDOM === node && !view.state.readOnly)
          candidates.push({
            type: "CodeMirror 6",
            obj: view,
            read: () => view.state.doc.toString(),
            write: (v) =>
              view.dispatch({
                changes: { from: 0, to: view.state.doc.length, insert: v },
              }),
          });
      } else if (
        node.matches("textarea:not([readonly]):not([disabled])") &&
        !node.closest(".monaco-editor,.CodeMirror,.cm-editor")
      ) {
        candidates.push({
          type: "Text editor",
          obj: node,
          read: () => node.value,
          write: (v) => {
            Object.getOwnPropertyDescriptor(
              HTMLTextAreaElement.prototype,
              "value",
            ).set.call(node, v);
            node.dispatchEvent(
              new Event("input", { bubbles: true, composed: true }),
            );
            node.dispatchEvent(new Event("change", { bubbles: true }));
          },
        });
      }
    }
    return candidates.length === 1 ? candidates[0] : null;
  };
  const startKey = key();
  let editor = get();
  if (
    !editor &&
    !find(cell, ".monaco-editor,.CodeMirror,.cm-editor").some(
      (n) => n.getClientRects().length,
    )
  ) {
    const text =
      find(
        cell,
        ".markdown,.markdown-body,.rendered_html,.text-cell-render,.text_cell_render,.cell-content",
      ).find((n) => n.getClientRects().length) || cell;
    const edit = find(
      cell,
      'button[aria-label="Edit text cell" i],button[title="Edit text cell" i],button[aria-label="Edit Markdown" i]',
    ).filter((n) => n.getClientRects().length && !n.disabled);
    if (edit.length === 1) edit[0].click();
    else
      text.dispatchEvent(
        new MouseEvent("dblclick", {
          bubbles: true,
          cancelable: true,
          composed: true,
          detail: 2,
          view: window,
        }),
      );
  }
  for (let i = 0; !editor && i < 30; i++) {
    await wait(100);
    editor = get();
  }
  if (!cell.isConnected || key() !== startKey || cell.dataset.lensText !== mark)
    return { error: "Target changed. Rescan the page." };
  if (!editor)
    return {
      error:
        "No supported editor found. Double-click the text cell, then use Read page and retry.",
    };
  const read = () => editor.read().replace(/\r\n/g, "\n");
  const source = read();
  if (replacement === null)
    return { source, type: editor.type, identity: startKey };
  if (source !== expected)
    return {
      error: "The live source changed. Read the page and preview again.",
    };
  editor.write(replacement);
  await wait(250);
  const after = get();
  if (
    !cell.isConnected ||
    key() !== startKey ||
    after?.obj !== editor.obj ||
    read() !== replacement
  )
    return {
      error: "Edit could not be verified. Inspect the cell before retrying.",
    };
  return { ok: true, type: editor.type };
}
