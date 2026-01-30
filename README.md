# File Comparison Tool

A user-friendly application for comparing two files with multiple comparison modes. Available in both **Desktop (tkinter)** and **Web (Flask)** versions.

## Features

- **Multiple Comparison Modes:**
  - Unified Diff: Shows differences in unified diff format
  - Context Diff: Shows differences in context diff format
  - Side by Side: Displays both files side-by-side with highlighted differences

- **User-Friendly Interface:**
  - Modern, beautiful UI design
  - Easy file selection (drag & drop supported in web version)
  - Color-coded differences (green for additions, red for deletions)
  - Scrollable text areas for large files
  - Tabbed interface for different views

- **File Support:**
  - Supports text files of any type
  - Handles different file encodings (UTF-8, Latin-1, CP1252)
  - Works with binary files (with fallback decoding)

## Requirements

- Python 3.6 or higher
- Flask (for web UI)
- tkinter (for desktop UI - usually included with Python)

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. If tkinter is not available on your system (for desktop version):
   - **Linux:** `sudo apt-get install python3-tk` (Ubuntu/Debian)
   - **macOS:** tkinter is included with Python
   - **Windows:** tkinter is included with Python

## Usage

### Web UI (Recommended)

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Select two files using the file upload boxes (drag & drop supported)

4. Choose your preferred comparison mode

5. Click "Compare Files" to see the differences

### Desktop UI

1. Run the desktop application:
   ```bash
   python file_comparison_app.py
   ```

2. Select the first file using the "Browse" button next to "File 1"

3. Select the second file using the "Browse" button next to "File 2"

4. Choose your preferred comparison mode:
   - **Unified Diff:** Standard unified diff format
   - **Context Diff:** Context diff format with surrounding lines
   - **Side by Side:** View both files simultaneously

5. Click "Compare Files" to see the differences

6. View results in the comparison results area:
   - Differences are highlighted in color
   - Use the tabs to switch between diff view and side-by-side view

## Features in Detail

### Unified Diff Mode
Shows changes in the standard unified diff format, commonly used in version control systems. Lines starting with `+` are additions, lines starting with `-` are deletions.

### Context Diff Mode
Similar to unified diff but includes more context lines around changes, making it easier to understand the surrounding code.

### Side by Side Mode
Displays both files in separate panels, making it easy to visually compare corresponding sections. Differences are highlighted with different background colors.

## Notes

- The application automatically handles different text encodings
- Large files may take a moment to process
- The comparison is case-sensitive
- Whitespace differences are shown in the comparison
- Web UI supports drag & drop file uploads
- Web UI is responsive and works on mobile devices

## License

This is a simple utility tool. Feel free to use and modify as needed.
