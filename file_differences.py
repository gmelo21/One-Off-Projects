def compare_files(file1, file2):
    with open(file1, "r", encoding="utf-8") as f1, open(file2, "r", encoding="utf-8") as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    max_len = max(len(lines1), len(lines2))

    differences = []
    for i in range(max_len):
        line_num = i + 1
        line1 = lines1[i].rstrip("\n") if i < len(lines1) else "<no line>"
        line2 = lines2[i].rstrip("\n") if i < len(lines2) else "<no line>"

        if line1 != line2:
            differences.append((line_num, line1, line2))

    if not differences:
        print("✅ The files are identical.")
    else:
        for line_num, line1, line2 in differences:
            print(f"Line {line_num}:")
            print(f"  {file1}: {line1}")
            print(f"  {file2}: {line2}")
            print("-" * 40)


if __name__ == "__main__":
    file1 = r"C:\Users\Guilherme\Desktop\chromaComparison\themeFactory\layout.json"
    file2 = r"C:\Users\Guilherme\Desktop\chromaComparison\themeFixed\layout.json"
    compare_files(file1, file2)
