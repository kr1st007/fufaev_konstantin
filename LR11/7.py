from pathlib import Path

def sum_lines():
    file = Path("LR11/input2.txt")
    result = Path("LR11/result.txt")
    lines = file.read_text().splitlines()
    sums = []
    for line in lines:
        numbers = list(map(int, line.split()))
        sums.append(str(sum(numbers)))
    result.write_text("\n".join(sums))
sum_lines()

