# Fetching VTU question papers

## Goal
As many past papers as can be found for the subject, going back as far as possible: every regular session (Dec/Jan, Jun/Jul) plus supplementary or makeup. Log what you actually found.

## Steps
1. `web_search` queries like: `VTU question papers <subject code> site:vtu.ac.in`, `VTU <subject name> question paper <year>`, `vtu.ac.in question papers <branch> <semester>`. Try the subject code and the subject name separately.
2. Prefer results on **vtu.ac.in** (official). `web_fetch` can only open URLs that appeared in search results or the user's message, so follow links from fetched pages rather than guessing URLs.
3. Fetch the paper (PDF extract text). Check: subject code matches, exam session and scheme are visible, all 5 modules present.
4. If text extraction comes back empty or garbled, the PDF is probably scanned. Say so, do not guess its contents; ask the user to upload it (then use the `pdf-reading` skill) or try another copy.
5. If the official site yields nothing, you may use other well-known study-material sites, but label them **unofficial** and note that content may be incomplete.
6. Keep a log: session, scheme, URL, status (read fully / partial / not found).

## Scheme check
The target is the **2025 scheme**. Include papers from older schemes only for topics still in the 2025 syllabus and mark them "older scheme". Fetch the 2025 scheme syllabus (vtu.ac.in) to map topics to modules. Run several search variations (different years, subject code and name, old and new subject codes) to find as many sessions as possible.

## Network note
If a fetch is blocked or fails, tell the user, and offer to continue with whatever papers were found or with uploaded PDFs.
