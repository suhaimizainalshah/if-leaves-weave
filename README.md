# If Leaves Weave

**If Leaves Weave** is a family of free and private tools for documents, plans and people, like separate pages woven into one book. Everything runs in your browser: there are no accounts, nothing is uploaded, and the tools work without internet once you have opened them.

## The tools at a glance

| Tool | Page | What it is for |
| --- | --- | --- |
| **If Leaves Weave PDF** | `index.html` | Edit, sign, fill, convert, compare, redact and organise PDFs, and turn Word files into PDFs |
| **Boards** | `boards.html` | Plan work in Kanban, Table and Timeline views |
| **Canvas** | `canvas.html` | An endless whiteboard for brainstorms and retrospectives |
| **Wall** | `wall.html` | A wall of posts others add to with a code, with no account or server |
| **Maps** | `maps.html` | Mind maps and concept maps |
| **Sociogram** | `sociogram.html` | See how a group connects, from nominations or a Google Form |
| **Genogram** | `genogram.html` | Family maps and ecomaps for casework |
| **Prototype** | `prototype.html` | Clickable app screens |

The PDF editor and the seven above share one design. Nine more have their own sections below: Ecomap, Maths, Cite, Study cards, Question bank, Mark, Rubric, Seating and Chronology. The **home page** (`home.html`) lists every tool and your recent work.

## If Leaves Weave PDF

### Pages and editing
- **Pages:** merge any number of PDFs, images and Word files; drag to reorder (or Move earlier and Move later on phones); rotate, duplicate, delete and insert blank pages; download selected pages as a new PDF.
- **Images to PDF:** choose **Images to PDF** on the start screen, then the page size: **fit each image** (each page the shape of its image), **A4** or **US Letter**, with no margins or small ones (1 cm). On paper, each image is centred and fitted, and a wide image gets a landscape page. Your choice is remembered on this device.
- **Edit and sign:** type text anywhere (Helvetica, Times or Courier, any size and colour, bold or italic); add signatures (draw, type in a script font, or upload a photo with its background removed, saved on your device for next time), images, ticks and crosses, highlighter, whiteout, freehand drawing and today’s date. Move, resize, duplicate and delete anything; arrow keys nudge.
- **Fill form:** finds the PDF’s own fillable fields (text boxes, tick boxes, drop-downs and option buttons) and can lock the answers.
- **Document properties:** title, author, subject and keywords, in the Pages panel.
- **Undo and redo** for everything (Ctrl+Z and Ctrl+Shift+Z), and Ctrl+S to download.

### Signing with others
- **Get it signed:** add up to five signers and mark where each one signs (signature, initials, date signed, full name or text), then download a signing file and email it.
- **Guided signing:** signers open the file in If Leaves Weave, are guided field by field, agree to sign electronically, and download the signed PDF. It ends with a signing record page (document ID, the original file’s fingerprint, who signed and when). With several signers, the file passes from one to the next by email. No server is involved.

### Splitting, numbering and stamping
- **Split:** every page, every N pages, or ranges such as `1-3, 5, 7-9`. Several files download as one ZIP.
- **Page numbers:** four styles, three positions, a start number, and cover pages skipped.
- **Watermark:** diagonal or straight text, with adjustable strength.
- **Bates numbering and stamps:** prefix, start number, digits and suffix (for example ABC000001), four positions, an optional stamp such as “CONFIDENTIAL”, and a white box for legibility. Number many PDFs in sequence: they download as a ZIP with an `index.csv` of each file’s range.

### Converting
- **Word to PDF:** open a `.docx`, or choose **Word to PDF** on the start screen, and it becomes PDF pages to edit, sign or redact. Text stays real and selectable; headings, lists, tables and images come through, in a simplified layout.
- **PowerPoint to PDF:** open a `.pptx`, or choose **PowerPoint to PDF** on the start screen, and each slide becomes a PDF page, with searchable text. Text boxes, titles and bullets (with sizes, bold, colours and alignment, and positions from the slide layout or master), shapes, pictures and slide backgrounds come through; charts, SmartArt, tables, gradients, theme colours and animations are not drawn. Older `.ppt` files need saving as `.pptx` first.
- **PDF to Word, PowerPoint or images:** a Word document (editable text, or an exact-look version with each page as a picture), a PowerPoint deck (one slide per page, with the page’s text in the speaker notes), or JPG and PNG images at screen, standard or print quality.
- **Compress:** three levels for scanned or photo-heavy PDFs. A “compressed” file that comes out bigger is never downloaded.

### Checking and comparing
- **Compare two versions:** every word added, removed or changed between two PDFs, page by page. Download the revised version with changes highlighted, the original with removals struck through, or a plain-text report.
- **Read text (OCR):** recognises text in scanned pages in 12 languages and saves a searchable PDF (an invisible text layer over the original pages) or a text file.

### Redacting
- **Redact by hand:** in Edit and sign, drag a black box over anything sensitive.
- **Find and redact (optional):** switch it on under **Pages → Optional tools**. It searches the page text, form boxes, comments and web links. It finds Singapore NRIC and FIN numbers (including masked ones), Malaysian MyKad numbers, UK National Insurance numbers, phone numbers, email addresses and card numbers (checked with the Luhn test), and optionally long account numbers, dates, Singapore postal codes and any names you type. Every match is listed, partly hidden, so you can untick anything that should stay visible.
- **True removal:** on download, every redacted page is rebuilt as an image, so hidden text is permanently removed, not just covered. The original page is also removed if a link or a form field elsewhere in the document points to it, and so are pages you delete or leave out. Details found by **Find and redact** are taken out of the document title and properties, and a message tells you when the file name still shows one. Boxes are measured from the real letter widths, with a safety margin.
- **Redaction report:** a plain-text record of what was removed, on which pages and when, with the redacted PDF’s **SHA-256 fingerprint** and an optional name and reason (such as a PDPA access request). It never includes the removed details.

### Sharing and teaching
- **Flipbook:** a self-contained page-turning HTML file, with spreads on wide screens, swipe, keys, full screen, find text, a page grid, zoom and links to a page (`…#page-12`). Page text is included for screen readers and search. **Preview first** opens it in a new tab before saving. A **website folder** option exports one image per page, a 1200 × 630 `preview.jpg` and link-preview tags. Links to `index.html#flipbook` open the tool ready to make one. Optionally, add a **Listen** button that reads the pages aloud with the reader’s own device voices (voice and speed choices, pause, and turning pages automatically); it is off unless you tick it. With it, you can add a short **spoken introduction**, heard once before the cover when someone starts listening from the first page and not shown on the pages, and optionally a **recording** of it in your own voice (record it in the browser or upload an audio file). The recording plays instead of the device voice; if it can’t play, the typed introduction is spoken. Single-file flipbooks carry the recording inside them; website folders save it as its own `intro` file.
- **Classroom:** read the document aloud with the browser’s voices; add paper pages (lined, handwriting, squared, graph, dotted, isometric, Cornell notes, music staves or blank, in A4 or US Letter); and record voice notes saved inside the PDF as attachments.

## The seven document tools

### Boards
- **Three views of the same cards:** Kanban, Table and Timeline.
- **Cards:** labels, owner, start and due dates, priority (low, medium, high or urgent) and checklists, with filters and CSV export.
- **Templates:** project plan and sprint board.
- **Action boards from AI Benar:** an AI Benar audit can open here as a board of fixes, through a link that never reaches a server.

### Canvas
- **Tools:** sticky notes, text, rectangles, ellipses, diamonds, frames, images, a pen, and connectors with labels, arrows, and dashed or curved lines.
- **Arranging:** align and spread evenly; keyboard shortcuts (S, T, R, O, D, C, P, F, I, V and H).
- **Templates:** team retrospective and SWOT analysis.

### Wall
A wall of posts, like a padlet, that other people add to **without accounts or a server**.
- **Layouts:** Wall (tiles of different heights), Columns (one per section, drag posts between them), Stream (one column, newest first) and Grid.
- **Posts:** a title, a message, a link, a picture and a colour, with the writer's name or anonymously. Pin, hide from shared links, move or delete.
- **Reactions and comments:** like, star or vote, and comments under each post, for a class or meeting to respond.
- **Collect posts:** share a contribute link. People open it, write a post and get a short **post code**, which they send you by email or
  chat. Choose **Add from codes** and paste them, or a whole email: every code in it is found. With approval switched on (the default),
  each post waits until you approve it. Damaged codes, duplicates and codes written for another wall are reported, not added.
  **Stop accepting the old link** gives a new link, and refuses codes from the old one.
- **Share:** a link that holds the wall as it is now, so anyone can see it and save their own copy. Hidden and waiting posts are left out;
  pictures are left out if they would make the link too long. Viewers can optionally add posts too, by code.
- **Present:** one post at a time, full screen, with the arrow keys.
- **Templates:** brainstorm, exit ticket, KWL chart, icebreaker and resource wall. **Export:** CSV, or print and save as PDF.
- **How it stays private:** the part of a link after "#" never reaches any server, and a post code is only sent when its writer sends it.
  Everything arriving in a link or a code is checked and cleaned: text is shown as text, only web links are kept, and only JPEG, PNG and
  WebP pictures are accepted.

### Maps
- **Mind maps by keyboard:** Tab adds a child idea, Enter a sibling, the arrow keys move, Space folds and F2 edits.
- **Concept maps:** linking phrases and labelled cross-links.
- **Details:** notes, tags, links, done marks and colours on every idea; three layouts (balanced, right and top-down); an outline view.
- **Export:** PNG, SVG and Markdown.

### Sociogram
- **Paste responses from a Google Form** or any spreadsheet: a name, up to three people to work with and up to three to avoid. Columns are recognised automatically, with a preview to correct them.
- **Forgiving name matching:** capitals, extra spaces, first names alone and small typos are matched when only one pupil fits; any remaining names are listed with the closest pupil suggested.
- **Messy data handled:** blank cells, choosing oneself, repeated names and repeat submissions (the latest answers count). Pupils named but who didn’t respond are added and marked.
- **The “prefer not” answers are optional:** without them, every measure uses positive choices only.
- **Layouts:** network, target and circle, with size and colour options.
- **Measures:** in-degree, out-degree, mutual choices, betweenness, harmonic closeness, eigenvector centrality, PageRank, clustering, Louvain communities, cliques and sociometric status (Coie, Dodge and Coppotelli, 1982), checked against the NetworkX library, with plain-English insights.
- **CSV import and export.**

### Genogram
- **Standard conventions** (McGoldrick, Gerson and Petry): symbols, couple and child lines, twins, relationship lines (close, distant, conflict, cut off, abuse and more), health shading, households (including non-family members such as a domestic helper), automatic layout and an automatic key.
- **Ecomap view:** the household in the centre, with systems around it (School, Work, Family Service Centre, ComCare, HDB, Faith community, RC or CC and more, or your own), each linked as strong, moderate, tenuous or stressful, with arrows for the flow of support (after Hartman, 1978).
- **Privacy mode:** initials only, for sharing.
- **Export:** PNG, SVG and a plain-text summary.

### Prototype
- **Screens from 14 parts,** with links between screens and a Play mode.
- **Describe a screen:** a starter that builds a screen from a sentence, by rules, offline (no AI).
- **Export:** a working clickable HTML prototype, or PNG pictures of screens.

## Across the PDF editor and the seven document tools
- **Home and navigation:** the logo in every tool goes to the home page; each tool’s **Home** button returns to its own templates and recent work; **Tools** (in the PDF tool) and **All If Leaves Weave tools** switch directly between tools.
- **Document actions:** every document has a **⋯** menu in the sidebar, on the home screen and in the top bar, with **Rename**, **Duplicate**, **Download as a file** and **Delete**. Deleting asks first and offers **Undo** for a few seconds. On a selected document, F2 renames it and the Delete key deletes it.
- **Saving:** the seven document tools save automatically in the browser, with undo and redo. **Back up** saves every document from all seven to one file, and **Open file** restores it on any device.
- **Send to If Leaves Weave PDF:** from Canvas, Maps, Sociogram, Genogram and Prototype, open the drawing as a PDF page to annotate, sign or redact. The hand-off stays on the device.
- **Checking what files really are:** every file’s first bytes show its real format, whatever its name says. Programs or web pages disguised as documents (such as a Windows program renamed `invoice.pdf`) are refused; misnamed files open as what they really are, with a note; older `.doc` files and HEIC photos get advice.
- **Compact mode:** **Compact** in the header (Ctrl+\ on Windows, Cmd+\ on a Mac) hides the side panel, which then slides in as a drawer.
- **Navigation aids:** menus open where they fit, flipping upward near the bottom of the screen.

## Compatibility
- **Browsers:** current versions of Chrome, Edge, Firefox and Safari, on computers, tablets and phones.
- **How to open it:** from a website (such as GitHub Pages) or a local web server. Browsers block parts of it when the files are opened directly from the computer.
- **Offline:** open the site once with internet and every page is kept on your device. A tool’s larger libraries are kept the first time it uses them. **Keep everything for offline** on the home page saves all of them (about 15 MB). **Read text** needs internet the first time you use each language, and **Cite** always needs it to look references up. With internet, you always get the newest version. The browser may clear kept files if the device runs short of space.
- **Install it:** browsers that support it can install If Leaves Weave as an app from the address bar or the Share menu.
- **Files it opens:** PDF; JPG, PNG, WebP, GIF, BMP and AVIF images; Word `.docx`; and PowerPoint `.pptx`.
- **Files it saves:** PDF, Word (`.docx`), PowerPoint (`.pptx`), JPG, PNG, SVG, CSV, Markdown, plain text, ZIP, HTML (flipbooks and prototypes) and If Leaves Weave files (`.ifleavesweave.json`).
- **Languages and scripts:** the interface is in English. Text recognition supports 12 languages. In PDFs it creates, non-Latin text (such as Chinese or Arabic) is saved as a crisp image of the text; Word to PDF warns when a document uses such scripts.
- **Accessibility:** every page passes the automated WCAG 2.x A and AA checks in axe-core, in light and dark mode. Menus, documents and most actions work with a keyboard (drawing with the pen needs a mouse, pen or touch). Every tool follows the system’s dark mode and respects reduced-motion settings.

## Privacy
- **Your files stay on your device:** documents, photos, drawings and answers are processed in the browser and never uploaded.
- **Anonymous counts:** visits and actions (such as downloads) are counted as anonymous totals with the free Abacus counter: no cookies, no names, no file names or contents, and no identifiers. Nothing is counted for browsers that send *Do Not Track* or *Global Privacy Control*, and the owner can stop counting their own visits on the `#stats` page. Like any web service, the counter sees the visitor’s IP address while handling a request.
- **Never counted:** flipbooks and other files you share contain no counters.
- **Sensitive work:** handle genograms, sociograms and redacted documents according to your organisation’s consent and data protection rules (for example the PDPA in Singapore or UK GDPR), and keep backups.

## Honest limits
- **Signatures are simple electronic signatures:** signers’ names and emails are recorded, not verified. Some documents (such as property deeds, wills or regulated contracts) need a qualified or witnessed signature.
- **Editing adds on top:** existing text in a PDF isn’t rewritten; cover it with whiteout and type over it.
- **Password-protected PDFs** need their password removed first. If Leaves Weave does not add passwords to PDFs.
- **Word to PDF simplifies layouts:** text boxes, columns, headers and footers may differ.
- **PDF to Word rebuilds text, headings and lists,** not exact layouts; use Exact look when appearance matters. Scanned PDFs contain no text to extract until **Read text** is used.
- **Compressing turns pages into images,** so their text can’t be selected or searched.
- **Automatic searches can miss details,** such as names in images: check each page before sharing a redacted document. If you draw boxes by hand, check the document properties and file name yourself too.
- **The Wall is not live.** Posts arrive only when their writers send you their codes, and a shared link shows the wall as it was when the
  link was made. A live wall, where posts appear as they are written, would need a server, which If Leaves Weave does not use.
- **Wall reactions and comments are yours:** they are added on your copy, for example while presenting. Contributors send posts, not likes.
- **Post codes and links are not secret:** anyone who has a contribute link can write a post for that wall, which is why approval is on by default.

## Third-party code
All bundled in `vendor/` unless noted, and loaded only when needed.

| Library | Used for | Licence |
| --- | --- | --- |
| pdf.js 4.10.38 | Reading and showing PDFs | Apache 2.0 |
| pdf-lib 1.17.1 | Building PDFs | MIT |
| JSZip 3.10.1 | ZIP files | MIT |
| docx 9.0.2 | Word export | MIT |
| PptxGenJS 3.12.0 | PowerPoint export | MIT |
| mammoth 1.13.0 | Reading Word files | BSD 2-Clause |
| jsPDF 4.2.1 and html2canvas 1.4.1 | Laying out Word files as PDF | MIT |
| Tesseract.js | Text recognition (downloaded from jsDelivr on first use) | Apache 2.0 |
| Hanken Grotesk, Caveat, Dancing Script and Great Vibes (via Fontsource) | Fonts, bundled in `fonts/` | SIL Open Font License 1.1 |

Licence texts for the Word libraries are in `vendor/LICENSE-*.txt`.

## Files
- **Home page:** `home.html`, for all seventeen tools.
- **Offline:** `sw.js` (with the list of files to keep), `offline.js` and `manifest.webmanifest`. When you add, rename or remove a file, update the lists in `sw.js`. `tests/test_offline.py` fails if they don’t match.
- **If Leaves Weave PDF:** `index.html`, `app.js`, `extras.js` and `compact.js`.
- **Document tools:** `boards.html`, `canvas.html`, `wall.html`, `maps.html`, `sociogram.html`, `genogram.html` and `prototype.html`, sharing `studio/` (`studio.css` and `studio/js/`).
- **Libraries and fonts:** `vendor/` and `fonts/`.

## Licence
This repository is licensed under the MIT licence — see `LICENSE`. The bundled third-party libraries keep their own licences, listed above.

## Marking (If Leaves Weave Mark)
Open **Mark work** (from the start screen or the tool switcher), then drop in a student’s PDF or image.
- **Tools:** pen (red ink by default), highlighter, line, arrow, box, circle, strike through, text comments, stamps (✓ ✗ ? ★ ☺, “Great!”, “See me” and your own, such as “7/10”), marks (+1, +2, +3, +0.5 or −1) with the page and overall totals, an eraser, and select-and-move. Undo and redo, six ink colours and three thicknesses.
- **Comment bank:** reusable comments for common feedback. Add your own; Shift-click removes one. Kept in this browser.
- **Audio comments:** record up to two minutes, pinned where it applies.
- **For the student:** their name, an overall comment and the marks out of a total.
- **Outputs:** a **marked PDF** (the original text stays selectable; audio comments and the feedback page are attached, with a note on page 1), a **feedback page** (one HTML file that opens on any phone or computer, with the marked pages, play buttons on each audio pin, all comments and the score), and **Save marking to continue later**.
- **Keys:** V select, P pen, H highlighter, L line, A arrow, R box, O circle, K strike, T text, S stamp, M marks, U audio, E eraser, [ and ] to change ink, Ctrl+Z and Ctrl+Y.
- **Why a feedback page:** most PDF viewers, including those in browsers and on phones, can’t play audio inside a PDF, so the feedback page is the reliable way for every student to hear it.

## Question bank (If Leaves Weave Question bank)
Turn question papers and their answer keys (PDF or Word) into a question bank spreadsheet, on your device.
- **Add papers in batches,** each marked as a question paper, a paper with its answers, or an answer key (matched to its paper automatically from the file name, or chosen).
- **What it reads:** question numbers (1., 1), Q1, Question 1), parts and sub-parts ((a), (i)), multiple-choice options (on separate lines or one line), marks ([2], (2 marks), [2m], 2 marks), Answer: lines, sections that restart numbering, answer sections at the end, and separate marking schemes or answer grids such as “1 B 2 C 3 A”. Word’s automatic numbering is rebuilt.
- **Layouts to choose from,** each with an example: numbered with parts, multiple choice, sections and question headings, marking schemes, and two-column or scanned pages.
- **Page settings:** each page is checked and flagged when it looks two-column, scanned or like an answer section, and can be read normally, by column, with text recognition, as answers, or skipped. A page that can’t be read is reported and skipped; the rest are still read.
- **Figures:** pictures are cropped next to their question. **Read labels** uses text recognition (downloaded once) to start a description; **Describe with AI** copies the figure and a ready-made prompt for your own AI assistant.
- **Review:** an editable table with checks (no answer, no marks, few options, possible duplicate, figure needing a description).
- **The bank:** kept in this browser; add batches over time, with duplicates skipped. Export a formatted **Excel** file (bold headings, frozen top row, filters, wrapped text), **CSV**, or a **Little Light Lit Course** file (multiple choice becomes quiz questions, the rest flashcards). Import a spreadsheet you exported to continue.
- **Note:** published exam papers are copyrighted. A bank for your own teaching is usually fine; check before sharing it.

## Cite (If Leaves Weave Cite)
Turn titles, messy references or DOIs, or a PDF’s reference list, into a correct reference list.
- **Paste** one per line, or **open a PDF**: it finds the References, Bibliography or Works cited section, joins entries that wrap onto several lines (numbered or with hanging indents), and also offers the paper itself, from the DOI on its first page.
- **Matching:** each is matched to its official record in CrossRef, with other possible matches to choose from, a “check” flag when the title differs from yours, “No match found” rather than a guess, and repeats kept once.
- **Six styles:** APA 7, Harvard (Cite Them Right), MLA 9, Chicago (author-date), IEEE and Vancouver, each with its in-text citation. Author-date styles are sorted alphabetically; IEEE and Vancouver are numbered in order.
- **Output:** copy for Word or Google Docs (with italics and hanging indents) or as plain text, or download BibTeX, RIS or CSL-JSON for Zotero, Mendeley or EndNote.
- **Privacy:** unlike most of If Leaves Weave, this tool sends the reference text (never the rest of a PDF) to CrossRef (api.crossref.org) to look it up. An optional email address, kept in this browser, gets faster service from CrossRef.
- **Always check** each reference against its source: records can be incomplete, and capitalisation of titles may need adjusting for your style.

## Maths (If Leaves Weave Maths)
Write maths without learning any code, then solve, graph and copy it.
- **Write:** type naturally (x^2, sqrt, 1/2, pi, int, sum become proper notation as you go) or use the on-screen maths keyboard. It can read the maths aloud.
- **Calculate:** exact answers (½ + ⅓ = 5/6, √50 = 5√2), decimal values, expanding and simplifying, and solving equations (x² − 5x + 6 = 0 gives x = 3, x = 2).
- **Graph:** any expression in x, or y = …, drawn as you type; drag to move and scroll to zoom.
- **Use it elsewhere:** copy as an image (it pastes into Google Docs, Slides and Word, with a description for screen readers), download PNG or SVG, or copy LaTeX, ASCIIMath or MathML. An optional link opens Wolfram|Alpha with your expression.
- **Private and offline:** everything runs on your device, and nothing is sent anywhere unless you choose Wolfram|Alpha. Recent equations are kept in this browser.
- **Open source inside:** MathLive (MIT), the CortexJS Compute Engine (MIT), MathJax (Apache 2.0) and function-plot (MIT), unmodified, with their licences in `vendor/` and a summary in `vendor/MATHS-NOTICES.md`.

## Ecomap
Map the people, groups and services around a person or family, after Hartman (1978): strong, normal, weak or stressful ties, and the direction of support. A circles-of-closeness view follows Antonucci (1986). Drag circles to arrange them; the list beside the map is the full editor, for keyboard and screen-reader users. “Draw it together” gives large touch controls for completing an ecomap with a young person. Export PNG or SVG, save or open a file, or print. Kept on this device; for casework, use initials.

## Study cards
Flashcards scheduled by FSRS (the open-source ts-fsrs, MIT), the method behind Anki’s modern scheduler: recall, reveal, then rate Again, Hard, Good or Easy, and each card comes back just before you’d forget it. Practice testing and distributed practice are rated the two highest-utility learning techniques (Dunlosky et al., 2013). Maths between $ signs is shown properly. Add cards one at a time, many at once (front | back), or from a CSV, including a Question bank export; download as CSV or as a full backup.

## Rubric
Build a rubric from criteria and levels (or start from an essay, presentation, lab report or group-work template), then mark with it: choose a student and click a description for each criterion. Totals, percentages and feedback written from the chosen descriptions appear as you go. Download every student’s marks as CSV, copy the rubric as a table for Word or Google Docs, or print it.

## Seating and groups
Rows of desks or tables, filled at random or A to Z, with “keep apart” pairs respected. Swap seats by dragging, or by choosing two seats with the keyboard. Make groups by number or size, keeping pairs apart and spreading tags (such as ability or gender) evenly. Student view flips the plan for projecting; save it as PNG or print it.

## Chronology
A dated record of significant events for casework and safeguarding: date (or approximate date), category, what happened, its source, significance and the action taken, kept in date order with a timeline that shows clusters. Filter by category, significance or words; export CSV (of what is shown), save a file or print. Everything stays on this device; record facts and sources, use initials, and follow your organisation’s policies.


## Tests
`pip install playwright pillow && python -m playwright install chromium && python tests/test_images_to_pdf.py`: Images to PDF with A4, US Letter and fit-to-image pages.

`pip install playwright pymupdf && python tests/test_redaction.py`: redacted details and deleted pages leave nothing behind anywhere in the downloaded file, form boxes and comments are searched, and ordinary pages, links and form fields are kept.

`pip install playwright pymupdf && python tests/test_import_xss.py`: signature requests, saved marking, chronologies, ecomaps, rubrics and cards made by someone else open safely, and normal files still open unchanged.

`python tests/test_offline.py`: the lists in `sw.js` are complete, every page opens without internet, and an update still arrives.
