
from pathlib import Path
def compare_files():
    file1 = Path("LR11/text1.txt").read_text().splitlines()
    file2 = Path("LR11/text2.txt").read_text().splitlines()
    for i in range(len(file1)):
        if file1[i] != file2[i]:
            return i + 1
    return 0
print(compare_files())
