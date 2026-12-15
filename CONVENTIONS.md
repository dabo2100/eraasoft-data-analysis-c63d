# Publishing conventions

Use one repository per course group. Keep all weeks and lectures here.

## Folder and file names

Use `week-NN/lecture-1-fri/` for Friday and `week-NN/lecture-2-tue/` for Tuesday. Use two digits for NN.

Each lecture folder contains `index.html` for the presentation. Use clear names such as `Lab-Practice.html`, `Task.html`, and data files ending in .db, .sql, .zip or .csv. Avoid spaces in filenames.

Publish student material only. Exclude instructor answers, instructor notes and build folders.

## Course page

List weeks from top to bottom, with Week 08 first and new weeks below. Each lecture card provides Open presentation, Dataset downloads, Lab and Task. Show “Coming soon” for missing tasks.

## Add a week or lecture

1. Copy the student files into the appropriate folder.
2. Edit the data block in `_tools/make_index.py` and update the week sections as needed.
3. Run `python _tools/make_index.py` from the repository root.
4. Update the lecture dates and links in README.md.
5. Test locally with `python -m http.server`, then commit and push to main.
