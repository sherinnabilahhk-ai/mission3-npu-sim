import json
import os

DATA_FILE = "data.json"
RESULT_FILE = "result.json"

TEMPLATES = {
    "X": [[1, 0, 1],
          [0, 1, 0],
          [1, 0, 1]],
    "+": [[0, 1, 0],
          [1, 1, 1],
          [0, 1, 0]],
}


# ---------- Level 1. 3x3 array input ----------

def parse_row(text):
    parts = text.split()
    if len(parts) != 3:
        raise ValueError("Enter exactly 3 numbers")
    row = []
    for p in parts:
        if p != "0" and p != "1":
            raise ValueError("Enter only 0 or 1")
        row.append(int(p))
    return row


def input_grid():
    print("Enter the 3x3 array, 3 values per row (0 or 1, separated by spaces)")
    grid = []
    for i in range(1, 4):
        while True:
            text = input(f"Row {i}: ")
            try:
                row = parse_row(text)
                break
            except ValueError as e:
                print(f"  Invalid input: {e}. Please try again.")
        grid.append(row)
    return grid


# ---------- Level 2. MAC score and classification ----------

def validate_grid(grid):
    if not isinstance(grid, list) or len(grid) != 3:
        raise ValueError("Not a 3x3 array")
    for row in grid:
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("Not a 3x3 array")
        for value in row:
            if type(value) is not int or value not in (0, 1):
                raise ValueError("Values must be 0 or 1")


def mac_score(grid, template):
    total = 0
    for i in range(3):
        for j in range(3):
            total = total + grid[i][j] * template[i][j]
    return total


def classify(grid):
    scores = {
        "X": mac_score(grid, TEMPLATES["X"]),
        "+": mac_score(grid, TEMPLATES["+"]),
    }
    if scores["X"] > scores["+"]:
        result = "X"
    elif scores["+"] > scores["X"]:
        result = "+"
    else:
        result = "UNKNOWN"
    return result, scores


# ---------- Level 3. Reading and writing JSON ----------

def load_patterns(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("patterns"), list):
        raise ValueError("Wrong format")
    return data["patterns"]


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def mode_user_input():
    grid = input_grid()
    result, scores = classify(grid)
    print(f"[MAC score] X={scores['X']}, +={scores['+']}")
    print(f"[Result] {result}")

    answer = input("Save to data.json? (y/n): ").strip().lower()
    if answer != "y":
        return
    name = input("Name to save (id): ").strip()

    if os.path.exists(DATA_FILE):
        try:
            patterns = load_patterns(DATA_FILE)
        except (ValueError, OSError):
            print("data.json format is broken. The array was not saved.")
            return
    else:
        patterns = []

    patterns.append({"id": name, "grid": grid})
    try:
        save_json(DATA_FILE, {"patterns": patterns})
        print(f"Saved to data.json. ({len(patterns)} total)")
    except OSError:
        print("Could not save data.json.")


def mode_analyze():
    if not os.path.exists(DATA_FILE):
        print("data.json not found.")
        return
    try:
        patterns = load_patterns(DATA_FILE)
    except (ValueError, OSError):
        print("data.json format is broken.")
        return

    print(f"[Analyze data.json] {len(patterns)} arrays")
    results = []
    for item in patterns:
        if isinstance(item, dict):
            pid = item.get("id", "?")
            grid = item.get("grid")
        else:
            pid = "?"
            grid = None
        try:
            validate_grid(grid)
            label, scores = classify(grid)
            print(f"{pid}: {label} (X={scores['X']}, +={scores['+']})")
            results.append({"id": pid, "label": label, "scores": scores})
        except ValueError as e:
            print(f"{pid}: INVALID ({e})")
            results.append({"id": pid, "label": "INVALID", "error": str(e)})

    try:
        save_json(RESULT_FILE, {"results": results})
        print("Results saved to result.json.")
    except OSError:
        print("Could not save result.json.")


# ---------- Level 4. Menu ----------

def main():
    while True:
        print()
        print("=== Mini NPU Simulator ===")
        print("[Select Mode]")
        print("1. User input (3x3)")
        print("2. Analyze data.json")
        print("0. Exit")
        choice = input("Select: ").strip()

        if choice == "1":
            mode_user_input()
        elif choice == "2":
            mode_analyze()
        elif choice == "0":
            print("Exiting the program.")
            break
        else:
            print("Please choose 0, 1, or 2.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting the program.")
