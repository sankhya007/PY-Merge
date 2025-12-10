import tkinter as tk
from tkinter import filedialog, messagebox
import os

class FileMergerApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("File Merger")
        self.geometry("650x400")
        self.files = []  # List of full paths

        # ====== UI ELEMENTS ======
        # Listbox (your "drop box" to control order)
        self.listbox = tk.Listbox(self, selectmode=tk.SINGLE, width=80, height=15)
        self.listbox.pack(pady=10)

        # Frame for buttons under listbox
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)

        self.add_btn = tk.Button(btn_frame, text="Add Files", width=12, command=self.add_files)
        self.add_btn.grid(row=0, column=0, padx=5, pady=2)

        self.remove_btn = tk.Button(btn_frame, text="Remove Selected", width=15, command=self.remove_selected)
        self.remove_btn.grid(row=0, column=1, padx=5, pady=2)

        self.up_btn = tk.Button(btn_frame, text="Move Up", width=10, command=self.move_up)
        self.up_btn.grid(row=0, column=2, padx=5, pady=2)

        self.down_btn = tk.Button(btn_frame, text="Move Down", width=10, command=self.move_down)
        self.down_btn.grid(row=0, column=3, padx=5, pady=2)

        self.clear_btn = tk.Button(btn_frame, text="Clear All", width=10, command=self.clear_all)
        self.clear_btn.grid(row=0, column=4, padx=5, pady=2)

        # Bottom frame for merge/quit
        bottom_frame = tk.Frame(self)
        bottom_frame.pack(pady=10)

        self.merge_btn = tk.Button(bottom_frame, text="Merge & Save", width=15, command=self.merge_files)
        self.merge_btn.grid(row=0, column=0, padx=10)

        self.quit_btn = tk.Button(bottom_frame, text="Quit", width=10, command=self.quit)
        self.quit_btn.grid(row=0, column=1, padx=10)

    # ====== HELPER METHODS ======

    def refresh_listbox(self):
        """Refresh the listbox to show current files list."""
        self.listbox.delete(0, tk.END)
        for path in self.files:
            self.listbox.insert(tk.END, os.path.basename(path))

    def add_files(self):
        """Open file dialog and add chosen files."""
        new_files = filedialog.askopenfilenames(
            title="Select files to merge",
            filetypes=[
                ("All files", "*.*"),
                ("Python files", "*.py"),
                ("Text files", "*.txt")
            ]
        )
        if not new_files:
            return

        # Avoid duplicates if you re-add same file
        for f in new_files:
            if f not in self.files:
                self.files.append(f)

        self.refresh_listbox()

    def remove_selected(self):
        """Remove the currently selected file from the list."""
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Info", "Please select a file to remove.")
            return

        index = selection[0]
        del self.files[index]
        self.refresh_listbox()

    def move_up(self):
        """Move selected file up in the order."""
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Info", "Please select a file to move.")
            return

        index = selection[0]
        if index == 0:
            return  # Already at top

        # Swap in list
        self.files[index - 1], self.files[index] = self.files[index], self.files[index - 1]
        self.refresh_listbox()
        self.listbox.select_set(index - 1)

    def move_down(self):
        """Move selected file down in the order."""
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("Info", "Please select a file to move.")
            return

        index = selection[0]
        if index == len(self.files) - 1:
            return  # Already at bottom

        self.files[index + 1], self.files[index] = self.files[index], self.files[index + 1]
        self.refresh_listbox()
        self.listbox.select_set(index + 1)

    def clear_all(self):
        """Clear the entire list."""
        self.files = []
        self.refresh_listbox()

    def merge_files(self):
        """Merge all files in order and save to a new file."""
        if not self.files:
            messagebox.showwarning("Warning", "No files to merge.")
            return

        # Ask where to save
        out_path = filedialog.asksaveasfilename(
            title="Save merged file as",
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("Python file", "*.py"), ("All files", "*.*")]
        )
        if not out_path:
            return

        try:
            with open(out_path, "w", encoding="utf-8", errors="replace") as out_f:
                for i, path in enumerate(self.files):
                    # Optional: add a header between files so you know which text came from where
                    out_f.write(f"\n\n# ===== FILE {i+1}: {os.path.basename(path)} =====\n\n")
                    with open(path, "r", encoding="utf-8", errors="replace") as in_f:
                        out_f.write(in_f.read())

            messagebox.showinfo("Success", f"Files merged into:\n{out_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")


if __name__ == "__main__":
    app = FileMergerApp()
    app.mainloop()
