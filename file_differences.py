"""
This script compares two text-based files line-by-line and reports any differences.
If the files differ, it displays the line number along with the contents of that line
from both files, making it easy to identify exactly what has changed. If no differences
are found, it confirms that the files are identical.
"""

def compare_files(file1, file2):
    # Open both files and read all lines into lists
    with open(file1, "r", encoding="utf-8") as f1, open(file2, "r", encoding="utf-8") as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    # Determine the length of the longer file so we can compare all lines
    max_len = max(len(lines1), len(lines2))

    differences = []

    # Loop through each line index
    for i in range(max_len):
        line_num = i + 1  # Human-readable line number (starting at 1)

        # Get the line from each file, or mark "<no line>" if that file is shorter
        line1 = lines1[i].rstrip("\n") if i < len(lines1) else "<no line>"
        line2 = lines2[i].rstrip("\n") if i < len(lines2) else "<no line>"

        # If the lines differ, record the difference
        if line1 != line2:
            differences.append((line_num, line1, line2))

    # Output results
    if not differences:
        print("✅ The files are identical.")
    else:
        for line_num, line1, line2 in differences:
            print(f"Line {line_num}:")
            print(f"  {file1}: {line1}")
            print(f"  {file2}: {line2}")
            print("-" * 40)


if __name__ == "__main__":
    # Paths of the two files to compare
    file1 = r"C:\Users\Guilherme\Desktop\chromaComparison\themeFactory\layout.json"
    file2 = r"C:\Users\Guilherme\Desktop\chromaComparison\themeFixed\layout.json"
    
    compare_files(file1, file2)
