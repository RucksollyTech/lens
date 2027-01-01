# Lens · Six hackathon checks
Disable the previous build. Extract the ZIP, open chrome://extensions, turn on Developer mode and choose Load unpacked → Lens. Refresh existing tabs. To use demo.html locally, enable Allow access to file URLs in Lens Details, or serve this folder via python3 -m http.server 8080 --bind 127.0.0.1 and open http://127.0.0.1:8080/demo.html.

1. Pin Lens in Chrome. Check for the teal ring in the toolbar and extension manager. Open Lens on demo.html and click What can I do?
2. Enter EC2 and choose Simplify page. Check for instances and security groups. Restore the original page.
3. Enter wireless keyboard and choose Guide me. Check the highlighted controls, then end the tour.
4. Ask “Which footer link leads to events?” Review the highlights and click No, stay here.
5. Under Notebook & Markdown import demo.ipynb. Enter “Shorten the solution to 3a and keep the equation” and click Edit. With local AI, review then reject or download the edited copy. Without local AI, show the outline and manual Studio editing instead.
6. In Studio open demo.ipynb. Edit a text cell, check the equation preview, undo, then export Markdown.

Avoid relying on live Colab writes for the demonstration. No cloud API key is required for navigation or manual edits.
