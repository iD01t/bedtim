# Bedtime Story Maker — Premium Pro Edition (v2.4.0)

Bedtime Story Maker is a polished, offline desktop application that crafts calming bedtime stories for children from just a topic, the child’s name and age. The Pro Edition introduces a refined dark theme, a resizable and responsive layout, and powerful export features, making it ready for real-world distribution.

## Features

- **Elegant glass‑morphism UI** with auto‑scaling starry background, glass‑like cards and clear input fields.
- **Bilingual interface** — English and French labels; adjustable tone and length settings.
- **Breathing and moral prompts** to gently guide children into relaxation.
- **Story library** built in. Save, load and delete stories from the app itself.
- **Exports** — copy to clipboard, save as `.txt`, `.html`, or `.pdf` (PDF export requires reportlab).
- **Cross‑platform** — runs on Windows, macOS and Linux with Python 3.8+.
- **Package ready** — easily create a stand‑alone `.exe` with PyInstaller.

## New in v2.4.0

- **Massively expanded templates** — dozens of new openings, segments and closings in both English and French languages ensure that no two stories ever feel the same.
- **Unique segment selection** — the generator now selects middle segments without repetition, preserving narrative flow while maximising variety.
- **Story templates in JSON** — the narrative structure still lives in `story_templates.json`. You can refine openings, segments, closings, breathing and moral lines without touching the code.

## Requirements

* **Python** 3.8 or later
* **Optional**:
  * `pillow` for crisp image scaling
  * `reportlab` for PDF export
  * `pyinstaller` for creating an executable

Install optional dependencies with:

```bash
pip install pillow reportlab
```

## Running

Download or clone the repository and navigate into the folder containing `main.py`. Then run:

```bash
python main.py
```

This will start the application. Use the form to enter a topic, child name and age, select a tone and length, and click **Generate** to create a story. You can save stories into the in‑app library, copy to clipboard, or export them as plain text, HTML or PDF (when reportlab is installed).

## Packaging for Windows

To build a distributable Windows executable, install PyInstaller and optional dependencies, then run:

```bash
pip install pillow reportlab pyinstaller
pyinstaller --onefile --windowed --name "Bedtime Story Maker" --icon icon.ico --hidden-import=PIL main.py
```

The resulting `Bedtime Story Maker.exe` will appear in the `dist` folder. Ensure the `background.png` and `icon.ico` files are shipped alongside the executable to retain the background and app icon.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.