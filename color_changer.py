"""
This application allows the user to open a text-based file, automatically detect
and list all color codes in the format `FF######`, display them visually, and
change them using a color picker. Each color shown in the GUI has both its
original and updated preview. After selecting new colors, the user can save the
file, and all occurrences of each selected hex code will be replaced.
"""

import re
import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox


def extract_hex_codes(file_path):
    """
    Scan the selected file and return:
    - A set of unique FF###### uppercase hex codes found in the file.
    - The full file content as a string.

    This allows us to replace only the exact matching codes later.
    """
    pattern = r"FF[0-9A-Fa-f]{6}"  # Pattern for values like FF123ABC
    with open(file_path, "r") as f:
        content = f.read()
    matches = re.findall(pattern, content)
    return {m.upper() for m in matches}, content


def update_file(file_path, content, replacements):
    """
    Replace each old hex value with its new selected value in the file content,
    then overwrite the file with the updated version.
    """
    for old, new in replacements.items():
        content = content.replace(old, new)
    with open(file_path, "w") as f:
        f.write(content)


class ColorEditorApp:
    def __init__(self, root):
        """
        Initialize window layout, variables, and UI elements.
        """
        self.root = root
        self.root.title("Hex Color Editor")
        self.root.geometry("400x300")

        # Allow resizing behavior
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)

        # State variables
        self.file_path = None
        self.content = ""
        self.hex_codes = {}
        self.replacements = {}

        # TOP: File open button
        top_frame = tk.Frame(root)
        top_frame.grid(row=0, column=0, sticky="ew")
        self.load_button = tk.Button(top_frame, text="Open File", command=self.load_file)
        self.load_button.pack(pady=8)

        # MIDDLE: Scrollable color display
        middle_frame = tk.Frame(root)
        middle_frame.grid(row=1, column=0, sticky="nsew")

        canvas = tk.Canvas(middle_frame)
        scrollbar = tk.Scrollbar(middle_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Enable mousewheel scrolling
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))

        self.canvas = canvas

        # BOTTOM: Save button
        bottom_frame = tk.Frame(root)
        bottom_frame.grid(row=2, column=0, sticky="ew")
        self.save_button = tk.Button(bottom_frame, text="Save Changes", command=self.save_changes, state=tk.DISABLED)
        self.save_button.pack(pady=8)


    def load_file(self):
        """Ask user to select a file, extract hex codes, and display them in the GUI."""
        file_path = filedialog.askopenfilename(title="Select a file")
        if not file_path:
            return

        self.file_path = file_path
        self.hex_codes, self.content = extract_hex_codes(file_path)
        self.replacements = {code: code for code in self.hex_codes}

        # Clear any previous results
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        if not self.hex_codes:
            messagebox.showinfo("No Colors Found", "No hex colors in format FF###### were found.")
            return

        # Display each color row (old + new + change button)
        for code in sorted(self.hex_codes):
            row = tk.Frame(self.scrollable_frame)
            row.pack(fill=tk.X, padx=10, pady=3)

            # Original color preview
            old_color_box = tk.Label(row, bg="#" + code[2:], width=10, height=2, relief="ridge")
            old_color_box.pack(side=tk.LEFT, padx=5)

            label = tk.Label(row, text=code, width=12)
            label.pack(side=tk.LEFT)

            arrow = tk.Label(row, text="→")
            arrow.pack(side=tk.LEFT, padx=5)

            # Updated color preview (changes on selection)
            new_color_box = tk.Label(row, bg="#" + code[2:], width=10, height=2, relief="ridge")
            new_color_box.pack(side=tk.LEFT, padx=5)

            # Button to choose new color
            btn = tk.Button(row, text="Change", command=lambda c=code, b=new_color_box: self.pick_color(c, b))
            btn.pack(side=tk.LEFT, padx=10)

        self.save_button.config(state=tk.NORMAL)


    def pick_color(self, code, new_color_box):
        """
        Open color picker, update preview box, and store replacement mapping.
        """
        color_tuple = colorchooser.askcolor(title=f"Pick new color for {code}")
        if color_tuple and color_tuple[1]:
            hex_color = color_tuple[1].upper().replace("#", "")
            new_code = f"FF{hex_color}"
            self.replacements[code] = new_code
            new_color_box.config(bg="#" + hex_color)


    def save_changes(self):
        """Write updated color codes into the file."""
        update_file(self.file_path, self.content, self.replacements)
        messagebox.showinfo("Success", "File updated successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ColorEditorApp(root)
    root.mainloop()
