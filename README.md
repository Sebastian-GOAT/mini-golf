# Mini golf game

## About

This is a simple minigolf game using Python with the Tkinter GUI library.

## Setup

1. Install Python, if not already installed.
2. Run the following commands to install the required packages:

```bash
pip install pillow
pip install pyinstaller
```

## Development

To run the game, simply run:

```bash
python main.py
```

## Build

To build the project into 1 executable file, run:

```bash
python -m PyInstaller main.py --onefile --noconsole
```

This will create some files and folders: `main.spec`, `build/` and `dist/`. You only care about the main.exe in `dist/`.
Make sure to include the `assets/` folder in `dist/`.