# Lens 0.5.9 user guide

Lens is a desktop Chrome extension for understanding websites, finding controls, taking guided tours and working with Markdown and Jupyter notebooks. This guide describes the features included in version 0.5.9 and their practical limits.

## Install and open

1. Extract the project ZIP to a folder you will keep on your computer.
2. Open `chrome://extensions` in desktop Chrome and enable Developer mode.
3. Choose **Load unpacked** and select the `Lens` folder containing `manifest.json`.
4. Disable older installed copies, pin Lens and refresh existing tabs.
5. Open a regular website and click the teal Lens icon. Click again to close it.

Choose **What can I do?** for shortcuts and editable examples. To open Studio directly, use Lens's **Options** entry in Chrome's extension manager. The hosted website distributes the ZIP. It does not install or run the extension automatically.

## Browser features and examples

| What you can do | How to use it | Example or result |
| --- | --- | --- |
| Understand a page | Open Lens and read its summary. Use **Rescan** after changes. | An overview of the website's main content. On-device AI improves summaries when available. |
| Simplify a page | Enter a goal and choose **Simplify page**. | “I want to create an EC2 instance” shows built-in EC2 console, walkthrough, instance-type and pricing destinations on AWS. |
| Find shopping categories | Enter a shopping goal and choose **Simplify page**. | “I need a wedding shoe” suggests available footwear categories and search controls. English and German category vocabulary is supported. |
| Follow a tour | Leave the goal empty and choose **Guide me**. | Highlights visible search, navigation, categories and other useful controls. |
| Take a focused tour | Enter a goal and choose **Guide me**. | “Show me my shopping bag” guides you to matching controls if present. |
| Find a link | Enter a question and choose **Find link**. | “Which footer link leads to events?” restricts matching to the footer. |
| Preview a destination | In a link result choose **Preview public page**, when offered. | Read a public title and description before opening the destination. |
| Explore related pages | Under **Explore this site**, choose **Find related pages**. | Enter “events”, review the proposed URLs and approve the search. |
| Continue a goal | Choose **Keep goal across pages** and navigate yourself. | Reapply a goal on up to four full page loads on the same origin and tab within ten minutes. |
| Change the layout | In the simplified view switch between grid and list. | Lens remembers the preference locally for that website origin. |
| Use voice | Choose **Speak** if available. | “Guide me pricing” or “Find link events”. Local US English recognition and microphone access are required. |
| Inspect site tools | Choose **Review WebMCP tools**. | View exposed tool descriptions and input schemas, enter JSON arguments, review and confirm a call. |

### Using the tour

Use **Next**, **Back**, **End tour** and the stop dropdown. **Highlights** selects representative stops. **All** includes the eligible list found by the scan. To discover a menu's options, open the menu yourself and choose **Rescan** in the tour. This rescan starts a whole-page tour.

Lens attempts to avoid hidden, clipped, obstructed and oversized controls. It can inspect up to 1,200 rendered controls plus main section headings. This is a scan limit, not a promise of complete website coverage. Closed shadow roots, frames, virtualized content and custom controls may be inaccessible.

The tour highlights controls without activating them. Use the original site for actions. **Original page** closes the simplified view. The small moving ring beside status text indicates processing. **Cancel** dismisses a pending page-analysis result.

### Link results and shopping suggestions

Teal highlights the selected link and amber highlights other matches. Use **Previous** or **Next match** to review them. **Yes, open new tab** follows the selected destination. **No, stay here** cancels. Ordinary links in the simplified view navigate directly.

Link summaries initially use visible labels and addresses. Preview and related-page exploration fetch only eligible same-origin public HTML, omit credentials and reject redirects and query URLs. They may fail on sites requiring sign-in or JavaScript rendering. Exploration checks up to four proposed pages after approval.

Shopping suggestions identify existing categories and search options. They do not verify inventory, prices or suitability for an occasion. If no relevant controls are found, try another term, expand a menu or use the site's own search. Lens is not a general internet search engine.

## Notebook and Markdown panel

Open Lens on Colab or JupyterLab. The panel provides a section list, detected text and code counts, and an outline. Local AI can generate a summary when supported. Summaries sample up to 32 short cell excerpts, so they may omit details in a long notebook.

- Use **Jump to a text cell** to navigate indexed sections.
- Use **Search notebook** to filter cell text.
- Use **Use visible text** to select a visible text cell.
- Highlight text on the page and choose **Use selection** to load it.
- Use **Read page** after scrolling or loading more cells.
- Load a local `.ipynb` or `.md` file for access to source content that the webpage has not rendered.

### Request an edit

1. Enter an instruction under **What should Lens change?**
2. Name the target, for example “Shorten the solution to 3a and preserve the equations and final answer.” You can also name a section such as “Simplify the evaluation section.”
3. Choose **Edit**. Lens attempts to locate a matching text cell and asks you to resolve ambiguous matches.
4. Check the original source and the proposed Markdown in the preview. Nearby cells provide context when available.
5. Choose the appropriate action below.

| Preview action | Effect |
| --- | --- |
| Reject & close | Leaves the source unchanged. |
| Copy suggestion | Copies the proposed Markdown for manual pasting. |
| Use in draft | Updates the Lens draft. It does not itself change the notebook. |
| Apply & download notebook | Saves a revised copy of an imported notebook. |
| Apply to text cell / Apply to Colab | Attempts a live edit only when a compatible editor is detected. |
| Edit in Studio | Opens the separate Studio workspace for further editing and AI options. |

Direct Colab editing remains experimental and did not work reliably in the user's live tests. The extension includes editor detection, source checks, verification and an Undo option for a supported live edit. These features do not guarantee compatibility or confirm Google Drive synchronization. For a dependable workflow, import the notebook into Studio, edit a copy and export it.

## Lens Studio

Choose **Open Studio** in Lens or open the extension's Options page. Studio can receive a draft, selection or page outline from Lens. This transfer is limited to 50,000 characters. To load the full notebook, choose **Upload notebook or Markdown** and select the local file.

Studio lets you:

- Open `.ipynb`, `.md`, `.markdown` and text files.
- Search and select cells, edit Markdown or code source, and preview equations.
- Add text or code cells and move them up or down.
- Undo and redo edits, copy text and read a combined notebook view.
- Review AI output, compare it with the original, insert it below a cell or replace the selected cell.

Studio never runs code. Editing a code cell clears its old outputs. It edits a separate copy and has no autosave, so export before closing the tab. Embedded HTML, images and interactive notebook outputs are not fully represented in the preview.

### AI tasks you can request

| Task | Example instruction |
| --- | --- |
| Answer questions | “What is the purpose of this exercise?” |
| Improve writing | “Rewrite this explanation in clear academic English.” |
| Explain mathematics | “Explain each step and define every symbol.” |
| Review reasoning | “Check this derivation and flag uncertain steps.” |
| Review an implementation | “Compare the instructions with the code and recorded outputs.” |
| Find unfinished work | “Identify exercises that appear unanswered.” |
| Explain code | “Explain this code line by line, including tensor shapes.” |
| Write explanations | “Generate a Markdown explanation of this implementation.” |
| Draft code | “Suggest an implementation, without running it.” |
| Interpret results | “Explain the validation results and limitations.” |
| Prepare a presentation | “Create a five-minute explanation of this exercise.” |
| Practice questions | “Generate lecturer questions with short answers.” |
| Make flashcards | “Create revision questions from this section.” |
| Organize a report | “Propose headings for a structured report.” |
| Translate | “Translate to German while preserving equations.” |
| Create tables | “Turn these experimental results into a Markdown table.” |
| Format equations | “Convert the equations into LaTeX.” |
| Draft documentation | “Write a GitHub README for this notebook.” |

Choose **Selected cell**, **Nearby cells and outputs** or **Notebook and text outputs**. Nearby scope includes two cells on either side. Text outputs are capped at 5,000 characters per cell. Large prompts can exceed model limits. AI suggestions require review and are not proof that code or mathematical reasoning is correct.

### Local and optional cloud AI

On-device AI is the default. Availability depends on Chrome, hardware and model support, and a model download may be required. There is no automatic cloud fallback.

OpenAI and Gemini are optional in Studio. Select the provider and model, review and redact the actual request, enter your API key and approve that individual request. Chrome asks for host access when needed. Provider charges and data policies apply. Lens does not save the key and clears the input after use. Do not include secrets in notebook material.

A screenshot under 8 MB can be attached for supported local multimodal AI. Remove it before using the cloud option. Screenshot support depends on the local model.

## Exports

| Format | Contents and limits |
| --- | --- |
| Notebook | The edited `.ipynb` copy, including unchanged cells and outputs. |
| Markdown | All cells represented as Markdown. Code uses fenced blocks. |
| Selected Markdown | The currently selected cell. |
| Python | Code-cell source only. |
| HTML | A standalone rendered document with MathML equations. |
| Print / PDF | Opens the browser print dialog. Choose Save as PDF. |
| Word | A basic text-based `.docx` draft. |
| PowerPoint | Basic text slides in `.pptx` format. |

Word and PowerPoint exports do not preserve full notebook layout, rich outputs or mathematical typesetting.

## Common problems

| Symptom | What to try |
| --- | --- |
| Lens will not open | Refresh the webpage, check that only one Lens copy is active and try a regular web page. Chrome internal pages can block injection. |
| No relevant results | Try another term, open the site menu and rescan, or use the site's search. |
| Tour skips an option | Make the option visible and use Rescan. The control may be unsupported or obstructed. |
| Local AI unavailable | Continue with navigation and manual editing, or open Studio for an approved cloud request. |
| A long notebook is incomplete | Download and import its `.ipynb` file. |
| Colab cannot apply a change | Copy the suggestion or edit and export a notebook copy through Studio. |
| Formula formatting changed | Import the original Markdown or notebook source instead of rendered page text. |
| Preview contains an error | Reject or edit the suggestion before applying. |

## Project contents and scope

The ZIP includes the extension source, Studio source, Colab bridge, manifest, icons, bundled libraries and licenses, examples, tests and instructions. The public landing website's source is maintained separately. AI model weights and personal API keys are not included.

The project remains a prototype. Tests include simulated pages, mock AI responses and a local Monaco integration. They do not establish compatibility with every live website or editor.
