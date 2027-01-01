# Lens 0.5.2 · Browser guide and Studio

Click What can I do? at the top of Lens or Studio. Choose a shortcut to see the relevant controls. Examples are editable. Direct Colab writing remains experimental.
Extract the ZIP. Disable older copies in chrome://extensions, turn on Developer mode, click Load unpacked and select the Lens folder containing manifest.json. Pin the extension and refresh your website. Click the toolbar icon to open or close Lens. To open Studio directly, use the extension's Options page.
You can view this app here https://get-lens-guide.tidycalf16.chatgpt.site/ .
Or simply download it here https://get-lens-guide.tidycalf16.chatgpt.site/Lens-v0.5.9.zip

## Browser
Enter a goal. Simplify page groups relevant controls. Guide me highlights them. Layout changes are saved locally by origin. Voice commands on supported systems include “guide me to pricing”, “simplify page EC2” and “find link events”. Local US English recognition requires its language pack and microphone access.

Try “Which footer link leads to events?” on demo.html. Allow file access temporarily or serve the extracted folder with python3 -m http.server 8080 --bind 127.0.0.1 and open http://127.0.0.1:8080/demo.html. Teal marks the current suggestion. Use Next match and confirm before opening. Preview requests the eligible same-origin page only when clicked and extracts its title and description. Normal focus cards can navigate directly.

In Explore this site, Find related pages proposes up to four same-origin public URLs. Inspect these before approving GET requests. Requests omit credentials and reject redirects and query URLs. Sites can still see the requests. Only static HTML and links are inspected. Keep goal across pages reapplies the goal after up to four full same-origin loads in this tab within ten minutes. Navigate yourself. Closing Lens stops following. Single-page apps may need Rescan. AWS public EC2 shortcuts are built in. Reopen Lens after cross-origin sign-in.

Review WebMCP tools lists callable tools if exposed through document.modelContext. Site tools are untrusted and may change account data. Check the JSON and confirm only calls you understand. No model executes a tool. Ordinary pages may expose none.

## Studio
Open Studio transfers the current Lens draft, otherwise selected text or a page outline, up to 50,000 characters, and the goal via temporary Chrome session storage. Use Open notebook or Markdown in Studio for the entire local file. In Colab download the notebook as .ipynb first. Studio edits a separate copy. It never runs code or writes directly into Colab. Code edits clear obsolete outputs. Export before closing. Review any suggestions before inserting or replacing. Use Undo and Redo for changes.

Choose an AI task and scope. Nearby means two cells on either side. Text outputs are capped at 5,000 characters per cell. Large prompts may exceed local capacity. Screenshots require local multimodal support. OpenAI and Gemini are optional, only in Studio. Choose a provider, review and redact the actual prompt and approve each request. Use a valid model ID available to your account. The dedicated extension page sends the prompt directly to the provider with your own API key. Provider charges and data policies apply. Chrome may remember host permissions. Lens never saves the key and clears the input on close. Do not send sensitive material. Local models may require a download. There is no automatic cloud fallback.

Exports include notebook, full or selected Markdown, Python code cells, HTML, print to PDF, basic text-based Word and PowerPoint. Office exports are drafts, not layout-preserving conversions. HTML math uses MathML. Notebook preview ignores embedded HTML, images and interactive outputs. The original notebook JSON retains untouched outputs. No autosave.

## Validation
Run python smoke.py with Python Playwright, Chromium and optional CHROME executable path. Run node worker-test.js for the simulated tab lifecycle. Tests use synthetic pages and mock provider and WebMCP responses. No authenticated account, live model, microphone, system print dialog or full extension installation was tested here. Browser controls inside closed shadow roots or frames can be inaccessible. AI results may be incorrect.

## 0.4.1 · Notebook keyboard fix
After installing, refresh the notebook page. In Notebook & Markdown search for 3a, select the solution, verify its full contents in step 2 and type a request into step 3. Preview rewrite uses local AI. Copy the suggestion, discard it or apply it to the Lens draft. Undo is available immediately after applying. For other models choose Edit in Studio. If a website still blocks editing, open Lens Options from chrome://extensions and load the notebook directly into Studio.

## 0.4.2 · Review rewrite
In Notebook & Markdown enter an instruction such as “Shorten 3a and preserve all equations” and click Preview rewrite. With an empty draft Lens tries to select a single matching numbered text cell. If you already have a draft it takes priority. Check the original before accepting. A dialog shows loading, errors, or a side-by-side editable proposal. Reject closes it. Use in draft affects Lens only. Apply to text cell requires a visible standard textarea within a recognized Markdown cell and unchanged source. Rich editors including Monaco and CodeMirror are excluded. Copy suggestion and paste into the text cell if the live editor is unsupported. For a reliable file workflow load a .ipynb under Notebook & Markdown, select its text cell, then Apply & download notebook. This exports a new file rather than overwriting the online notebook. Studio remains an alternative if local AI is unavailable.

## 0.5 · Notebook first
Open Lens on Colab or JupyterLab. Notebook & Markdown shows a local outline immediately and automatically requests a summary if the on-device model is available. Summarize manually to retry. The summary samples up to 32 short cell excerpts across the notebook. Use Read page after scrolling or loading additional cells. For full indexing import an .ipynb. Imported notebooks include code and saved text output excerpts in local context. No code runs.

Enter “Shorten the solution to 3a” or “Simplify the evaluation section” and click Edit. Lens matches cell headings, asks you to resolve ties, and gives the local model up to two nearby cells on either side. Check the original and the proposed Markdown. Only one text cell can be edited per preview. Use visible text picks the first visible text cell. The section list jumps to any indexed text cell. Changes to live pages still require a compatible textarea or manual paste. Imported edits download a new notebook. Studio remains separate and optional.

## 0.5.1 · Direct Colab Markdown edits
Test on a copy first. Refresh your Colab tab after installing. Choose a Markdown cell or name it in your request and press Edit. Lens attempts to open the cell for editing and uses the editor's raw source for comparison when supported. Review the original and the proposed text. Apply to Colab is shown only when Lens can read a compatible live editor. It rechecks the cell and exact source, uses the editor's edit operation, waits and checks the resulting value. Verify Colab's save indicator separately. Undo last Colab edit restores the previous Markdown if the cell remains mounted and unchanged. Undo is for the latest verified change during this Lens session. Leave the extension open to use it.

If automatic activation fails, double-click the Markdown cell first, choose Read page and try again. A compatible source editor must be exposed to the page. Unavailable, read-only, embedded or unrecognized editors may require Copy suggestion or .ipynb import. Never retry an unverified write without checking the actual cell. This build adds no new extension permissions. The bridge only handles a marked text cell in the top-level Colab origin. No code is run.

The local integration test uses real Monaco 0.52.2, a simulated page, message transport and model. Set MONACO to the path of monaco-editor/min and run python colab-test.py with Playwright and CHROME as above. CodeMirror support is experimental. Live Colab and Drive sync were not verified.

## 0.5.4 · Hackathon feedback
Guide me and Simplify page show a cancellable loading overlay. Cancelling dismisses the pending result. Rewrites display an animated status banner. In Studio choose Upload notebook or Markdown to open a local file. The Colab integration now allows the cell to receive focus during activation and can use a labeled text-edit button. Direct Colab writing remains experimental. Use Studio and export a copy for a reliable demo.

## 0.5.5 · Guided tour
Leave the goal empty and choose Guide me for a grouped overview. Search, navigation, filters and common shopping actions take priority. Lens checks target visibility and skips many hidden, clipped, covered and carousel controls. The pointer connects each explanation to its target. Some custom controls may be skipped. Use a specific goal to narrow the tour. Tested with a simulated storefront, not live Zalando.

## 0.5.6 · Expanded tours
Leave the goal empty and choose Guide me. Highlights includes representative controls from across the page, without the previous seven-stop limit. Use the dropdown to jump directly to a stop. When additional items exist, All shows the entire eligible list. Highlights switches back. Open a site menu manually and click Rescan in the tour to look for newly exposed choices. Rescan switches to a whole-page tour. With a goal, Guide me initially uses the matching controls only.

Coverage depends on what the current page exposes. The initial scan considers up to 1,200 rendered controls plus main section headings. Duplicate, hidden, obstructed and oversized controls may be skipped. Lens does not click links or expand menus during the tour.

## 0.5.7 · Inline loading
A small spinning ring beside the loading text replaces the full-screen loader and dark rewrite banner. Cancel remains available. Reduced motion uses a stationary indicator.

## 0.5.8 · Search relevance
Simplify page and targeted tours now show a no-match notice when the current page has no matching controls. Local AI can rank the shortlist only. Matching also considers URL path words.

## 0.5.9 · Shopping suggestions
Recognizes common English and German shopping categories. If the exact item is unavailable, Lens suggests the website search and relevant categories. Suggestions do not verify inventory.
