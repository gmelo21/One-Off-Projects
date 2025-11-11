import re
import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox


def extract_hex_codes(file_path):
    """Extract FF###### hex codes and return a set of unique values along with the file content."""
    pattern = r"FF[0-9A-Fa-f]{6}"  # Regex pattern to match FF###### format
    with open(file_path, "r") as f:
        content = f.read()  # Read the content of the file
    matches = re.findall(pattern, content)  # Find all matches of the pattern
    return {m.upper() for m in matches}, content  # Return unique uppercase hex codes and file content


def update_file(file_path, content, replacements):
    """Replace all hex codes in the content and write the updated content back to the file."""
    for old, new in replacements.items():  # Iterate through replacements
        content = content.replace(old, new)  # Replace old code with new one
    with open(file_path, "w") as f:
        f.write(content)  # Write updated content back to the file


class ColorEditorApp:
    def __init__(self, root):
        """Initialize the application with basic settings and UI components."""
        self.root = root
        self.root.title("Hex Color Editor")
        self.root.geometry("400x300")  # Set initial window size (width x height)

        # Allow middle frame to expand when resizing
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)

        # Initialize class variables
        self.file_path = None
        self.content = ""
        self.hex_codes = {}
        self.replacements = {}

        # --- TOP FRAME (fixed) ---
        top_frame = tk.Frame(root)
        top_frame.grid(row=0, column=0, sticky="ew")  # Grid layout to place the "Open File" button
        self.load_button = tk.Button(top_frame, text="Open File", command=self.load_file)
        self.load_button.pack(pady=8)  # Button to open the file

        # --- MIDDLE SCROLLABLE FRAME (for displaying color codes) ---
        middle_frame = tk.Frame(root)
        middle_frame.grid(row=1, column=0, sticky="nsew")  # Middle frame to hold scrollable content

        # Create canvas and scrollbar for scrolling color list
        canvas = tk.Canvas(middle_frame)
        scrollbar = tk.Scrollbar(middle_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas)  # Frame to hold color swatches

        # Update the scrollable region when content changes
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        # Create window inside canvas to display scrollable content
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Pack canvas and scrollbar into the middle frame
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Add mouse scroll support
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(-1 * (e.delta // 120), "units"))

        self.canvas = canvas  # Store reference to the canvas for future use

        # --- BOTTOM FRAME (fixed) ---
        bottom_frame = tk.Frame(root)
        bottom_frame.grid(row=2, column=0, sticky="ew")  # Bottom frame to hold the "Save Changes" button
        self.save_button = tk.Button(bottom_frame, text="Save Changes", command=self.save_changes, state=tk.DISABLED)
        self.save_button.pack(pady=8)  # Button to save changes to the file


    def load_file(self):
        """Load the selected file, extract hex color codes, and display them."""
        file_path = filedialog.askopenfilename(title="Select a file")  # Open file dialog to select file
        if not file_path:
            return  # Exit if no file was selected

        self.file_path = file_path
        self.hex_codes, self.content = extract_hex_codes(file_path)  # Extract hex codes from the file
        self.replacements = {code: code for code in self.hex_codes}  # Prepare replacements dictionary

        # Clear previous color widgets before loading new ones
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Show a message if no valid hex codes are found
        if not self.hex_codes:
            messagebox.showinfo("No Colors Found", "No hex colors in format FF###### were found.")
            return

        # Display each hex color code with a color swatch and change button
        for code in sorted(self.hex_codes):
            row = tk.Frame(self.scrollable_frame)
            row.pack(fill=tk.X, padx=10, pady=3)  # Create a row for each color

            # Old color box (display original color)
            old_color_box = tk.Label(row, bg="#" + code[2:], width=10, height=2, relief="ridge")
            old_color_box.pack(side=tk.LEFT, padx=5)

            label = tk.Label(row, text=code, width=12)  # Display the hex color code
            label.pack(side=tk.LEFT)

            arrow = tk.Label(row, text="→")  # Arrow between old and new colors
            arrow.pack(side=tk.LEFT, padx=5)

            # New color box (allows the user to change the color)
            new_color_box = tk.Label(row, bg="#" + code[2:], width=10, height=2, relief="ridge")
            new_color_box.pack(side=tk.LEFT, padx=5)

            # Button to pick a new color
            btn = tk.Button(row, text="Change", command=lambda c=code, b=new_color_box: self.pick_color(c, b))
            btn.pack(side=tk.LEFT, padx=10)

        # Enable the save button once colors are loaded
        self.save_button.config(state=tk.NORMAL)

    def pick_color(self, code, new_color_box):
        """Open a color picker dialog and set the selected color for the specified code."""
        color_tuple = colorchooser.askcolor(title=f"Pick new color for {code}")  # Open color chooser dialog
        if color_tuple and color_tuple[1]:
            hex_color = color_tuple[1].upper().replace("#", "")  # Get the hex value of the selected color
            new_code = f"FF{hex_color}"  # Format the new color code
            self.replacements[code] = new_code  # Update the replacements dictionary
            new_color_box.config(bg="#" + hex_color)  # Change the color box to the new color

    def save_changes(self):
        """Save the updated content with replaced hex codes back to the file."""
        update_file(self.file_path, self.content, self.replacements)  # Apply replacements and update file
        messagebox.showinfo("Success", "File updated successfully!")  # Show success message


if __name__ == "__main__":
    root = tk.Tk()
    app = ColorEditorApp(root)
    root.mainloop()
