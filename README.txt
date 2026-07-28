# Excel Multi-Window Launcher

A lightweight, invisible background wrapper designed to fix the MDI (Multiple Document Interface) limitation in **Microsoft Excel 2007/2010**. 

It forces Excel to open each file in a separate application window (process) upon double-clicking, enabling effortless multi-monitor workflows without keeping any background service running.

---

## Key Features

- **Zero Background Resource Usage**: Runs instantly upon file open and terminates immediately (0.1s execution time).
- **Seamless Integration**: Replaces default file association so you can double-click `.xlsx` or `.xls` files as usual.
- **No Registry Hacks Needed**: Pure Python wrapper utilizing Windows process isolation (`subprocess.Popen`).

---

## How It Works

1. When you double-click an Excel file, Windows passes the file path to this launcher.
2. The launcher spawns a **brand-new Excel process** (`EXCEL.EXE`) loaded with that file.
3. The launcher exits immediately, leaving a completely independent Excel window open.

---

## Installation & Setup Guide

### Step 1. Get the Executable (`.exe`)
You can either download the pre-compiled executable from the [Releases](../../releases) tab or build it yourself using PyInstaller.

#### To Build Yourself:
```bash
pip install pyinstaller
pyinstaller --noconsole --onefile -i excel_icon.ico excel_opener.py
```

### Step 2. Set as Default Program (One-time Setup)
1. Place `excel_opener.exe` in a safe location (e.g., `C:\Program Files\ExcelOpener\`).
2. Right-click any Excel file (`.xlsx` or `.xls`).
3. Select **Open with** -> **Choose another app**.
4. Scroll down and click **Look for another app on this PC**.
5. Select `excel_opener.exe`.
6. Check the box **"Always use this app to open .xlsx files"** and click **OK**.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.