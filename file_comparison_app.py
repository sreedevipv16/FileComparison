import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from difflib import unified_diff, context_diff
import os


class FileComparisonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Comparison Tool")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        self.file1_path = None
        self.file2_path = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="File Comparison Tool",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        title_label.pack(pady=20)
        
        # File selection frame
        file_frame = tk.Frame(self.root, bg="#f0f0f0")
        file_frame.pack(pady=10, padx=20, fill="x")
        
        # File 1 selection
        file1_frame = tk.Frame(file_frame, bg="#f0f0f0")
        file1_frame.pack(fill="x", pady=5)
        
        tk.Label(
            file1_frame,
            text="File 1:",
            font=("Arial", 12),
            bg="#f0f0f0",
            width=10,
            anchor="w"
        ).pack(side="left")
        
        self.file1_label = tk.Label(
            file1_frame,
            text="No file selected",
            font=("Arial", 10),
            bg="#fff",
            fg="#666",
            relief="sunken",
            anchor="w",
            padx=10,
            pady=5
        )
        self.file1_label.pack(side="left", fill="x", expand=True, padx=5)
        
        tk.Button(
            file1_frame,
            text="Browse",
            command=self.select_file1,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
            padx=15,
            pady=5,
            cursor="hand2"
        ).pack(side="left", padx=5)
        
        # File 2 selection
        file2_frame = tk.Frame(file_frame, bg="#f0f0f0")
        file2_frame.pack(fill="x", pady=5)
        
        tk.Label(
            file2_frame,
            text="File 2:",
            font=("Arial", 12),
            bg="#f0f0f0",
            width=10,
            anchor="w"
        ).pack(side="left")
        
        self.file2_label = tk.Label(
            file2_frame,
            text="No file selected",
            font=("Arial", 10),
            bg="#fff",
            fg="#666",
            relief="sunken",
            anchor="w",
            padx=10,
            pady=5
        )
        self.file2_label.pack(side="left", fill="x", expand=True, padx=5)
        
        tk.Button(
            file2_frame,
            text="Browse",
            command=self.select_file2,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
            padx=15,
            pady=5,
            cursor="hand2"
        ).pack(side="left", padx=5)
        
        # Comparison options frame
        options_frame = tk.Frame(self.root, bg="#f0f0f0")
        options_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(
            options_frame,
            text="Comparison Mode:",
            font=("Arial", 12),
            bg="#f0f0f0"
        ).pack(side="left", padx=5)
        
        self.comparison_mode = tk.StringVar(value="unified")
        tk.Radiobutton(
            options_frame,
            text="Unified Diff",
            variable=self.comparison_mode,
            value="unified",
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side="left", padx=10)
        
        tk.Radiobutton(
            options_frame,
            text="Context Diff",
            variable=self.comparison_mode,
            value="context",
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side="left", padx=10)
        
        tk.Radiobutton(
            options_frame,
            text="Side by Side",
            variable=self.comparison_mode,
            value="side_by_side",
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side="left", padx=10)
        
        # Compare button
        compare_button = tk.Button(
            self.root,
            text="Compare Files",
            command=self.compare_files,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10,
            cursor="hand2"
        )
        compare_button.pack(pady=15)
        
        # Results frame
        results_frame = tk.Frame(self.root, bg="#f0f0f0")
        results_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(
            results_frame,
            text="Comparison Results:",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        ).pack(anchor="w", pady=(0, 5))
        
        # Create notebook for different views
        self.notebook = ttk.Notebook(results_frame)
        self.notebook.pack(fill="both", expand=True)
        
        # Unified/Context diff tab
        self.diff_text = scrolledtext.ScrolledText(
            self.notebook,
            wrap=tk.WORD,
            font=("Courier", 10),
            bg="#fff",
            fg="#000"
        )
        self.notebook.add(self.diff_text, text="Diff View")
        
        # Side by side tab
        side_by_side_frame = tk.Frame(self.notebook)
        self.notebook.add(side_by_side_frame, text="Side by Side")
        
        # Left file text area
        left_frame = tk.Frame(side_by_side_frame)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 2))
        
        tk.Label(
            left_frame,
            text="File 1",
            font=("Arial", 10, "bold"),
            bg="#e3f2fd"
        ).pack(fill="x")
        
        self.left_text = scrolledtext.ScrolledText(
            left_frame,
            wrap=tk.NONE,
            font=("Courier", 10),
            bg="#fff",
            fg="#000"
        )
        self.left_text.pack(fill="both", expand=True)
        
        # Right file text area
        right_frame = tk.Frame(side_by_side_frame)
        right_frame.pack(side="right", fill="both", expand=True, padx=(2, 0))
        
        tk.Label(
            right_frame,
            text="File 2",
            font=("Arial", 10, "bold"),
            bg="#fff3e0"
        ).pack(fill="x")
        
        self.right_text = scrolledtext.ScrolledText(
            right_frame,
            wrap=tk.NONE,
            font=("Courier", 10),
            bg="#fff",
            fg="#000"
        )
        self.right_text.pack(fill="both", expand=True)
        
    def select_file1(self):
        filename = filedialog.askopenfilename(
            title="Select File 1",
            filetypes=[("All Files", "*.*"), ("Text Files", "*.txt"), ("Python Files", "*.py")]
        )
        if filename:
            self.file1_path = filename
            self.file1_label.config(text=os.path.basename(filename), fg="#000")
            
    def select_file2(self):
        filename = filedialog.askopenfilename(
            title="Select File 2",
            filetypes=[("All Files", "*.*"), ("Text Files", "*.txt"), ("Python Files", "*.py")]
        )
        if filename:
            self.file2_path = filename
            self.file2_label.config(text=os.path.basename(filename), fg="#000")
    
    def read_file(self, filepath):
        """Read file content, handling different encodings."""
        encodings = ['utf-8', 'latin-1', 'cp1252']
        for encoding in encodings:
            try:
                with open(filepath, 'r', encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        # If all text encodings fail, read as binary
        try:
            with open(filepath, 'rb') as f:
                return f.read().decode('utf-8', errors='replace')
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def compare_files(self):
        if not self.file1_path or not self.file2_path:
            messagebox.showwarning("Warning", "Please select both files before comparing.")
            return
        
        try:
            file1_content = self.read_file(self.file1_path)
            file2_content = self.read_file(self.file2_path)
            
            file1_lines = file1_content.splitlines(keepends=True)
            file2_lines = file2_content.splitlines(keepends=True)
            
            mode = self.comparison_mode.get()
            
            # Clear previous results
            self.diff_text.delete(1.0, tk.END)
            self.left_text.delete(1.0, tk.END)
            self.right_text.delete(1.0, tk.END)
            
            if mode == "unified":
                diff = list(unified_diff(
                    file1_lines,
                    file2_lines,
                    fromfile=os.path.basename(self.file1_path),
                    tofile=os.path.basename(self.file2_path),
                    lineterm=''
                ))
                self.diff_text.insert(1.0, ''.join(diff))
                self.highlight_diff(self.diff_text, diff)
                
            elif mode == "context":
                diff = list(context_diff(
                    file1_lines,
                    file2_lines,
                    fromfile=os.path.basename(self.file1_path),
                    tofile=os.path.basename(self.file2_path),
                    lineterm=''
                ))
                self.diff_text.insert(1.0, ''.join(diff))
                self.highlight_diff(self.diff_text, diff)
                
            elif mode == "side_by_side":
                self.left_text.insert(1.0, file1_content)
                self.right_text.insert(1.0, file2_content)
                
                # Highlight differences in side-by-side view
                self.highlight_side_by_side(file1_lines, file2_lines)
                self.notebook.select(1)  # Switch to side-by-side tab
            
            # Show summary
            if file1_content == file2_content:
                messagebox.showinfo("Comparison Complete", "Files are identical!")
            else:
                num_diffs = len([line for line in diff if line.startswith(('+', '-')) and not line.startswith(('+++', '---'))])
                messagebox.showinfo(
                    "Comparison Complete",
                    f"Files differ.\nFound {num_diffs} differences."
                )
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during comparison:\n{str(e)}")
    
    def highlight_diff(self, text_widget, diff_lines):
        """Highlight differences in the diff view."""
        text_widget.tag_config("added", background="#c8e6c9", foreground="#2e7d32")
        text_widget.tag_config("removed", background="#ffcdd2", foreground="#c62828")
        text_widget.tag_config("header", background="#e0e0e0", foreground="#424242")
        
        line_num = 1
        for line in diff_lines:
            if line.startswith('+') and not line.startswith('+++'):
                text_widget.tag_add("added", f"{line_num}.0", f"{line_num}.end")
            elif line.startswith('-') and not line.startswith('---'):
                text_widget.tag_add("removed", f"{line_num}.0", f"{line_num}.end")
            elif line.startswith(('+++', '---', '@@')):
                text_widget.tag_add("header", f"{line_num}.0", f"{line_num}.end")
            line_num += 1
    
    def highlight_side_by_side(self, file1_lines, file2_lines):
        """Highlight differences in side-by-side view."""
        from difflib import SequenceMatcher
        
        self.left_text.tag_config("diff", background="#ffcdd2")
        self.right_text.tag_config("diff", background="#c8e6c9")
        
        matcher = SequenceMatcher(None, file1_lines, file2_lines)
        
        left_pos = 1
        right_pos = 1
        
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == 'replace' or tag == 'delete':
                # Highlight in left (file1)
                start_line = left_pos
                for i in range(i1, i2):
                    self.left_text.tag_add("diff", f"{start_line}.0", f"{start_line}.end")
                    start_line += 1
            
            if tag == 'replace' or tag == 'insert':
                # Highlight in right (file2)
                start_line = right_pos
                for j in range(j1, j2):
                    self.right_text.tag_add("diff", f"{start_line}.0", f"{start_line}.end")
                    start_line += 1
            
            if tag != 'delete':
                right_pos += (j2 - j1)
            if tag != 'insert':
                left_pos += (i2 - i1)


def main():
    root = tk.Tk()
    app = FileComparisonApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
