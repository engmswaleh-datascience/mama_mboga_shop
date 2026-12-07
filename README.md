# 🐍 Python Practice: Basics, Strings, and Arithmetic

A collection of beginner Python exercises covering variables, user input, arithmetic operators, string manipulation, and parsing real-world text data.

---

## 📁 Project Structure

```text
├── shop.py          # Section A: Mama Mboga Shop Assistant
├── practice.py      # Sections B, C, & D: Arithmetic, String Methods, & M-Pesa Reader
├── screenshots/     # Output screenshots for each program
└── README.md
```

---

## 📝 Overview of Tasks

### 🥬 Section A: Mama Mboga Shop Assistant (`shop.py`)
An interactive command-line program for a local vegetable stall that:
- Displays a welcome message and item price list (`sukuma`, `tomatoes`, `onions`, `potatoes`, `carrots`).
- Greets customers by name using `input()`.
- Calculates and prints the total cost based on the selected item and quantity.

### ➗ Section B: Arithmetic Operators (`practice.py`)
Hands-on calculations using `+`, `-`, `*`, `/`, `//`, `%`, and `**`:
- Transport cost totals and splitting bills (`/` vs `//` and `%`).
- Packaging remainder calculations (`47` chapatis in bags of `6`).
- Compound interest calculation rounded to 2 decimal places.
- Time conversion (minutes to hours and remaining minutes) and operator precedence.

### 🔤 Section C: String Methods (`practice.py`)
Cleaning, validating, and transforming strings using built-in methods:
- Whitespace removal and title formatting (`.strip()`, `.title()`, `len()`).
- Email validation and slicing (`.lower()`, `.endswith()`, `.find()`).
- Word counting, replacement, and splitting (`.count()`, `.replace()`, `.split()`).
- Phone number formatting (`+254...`) with `.isdigit()` and joining lists with `.join()`.

### 📱 Section D: Mini Project – M-Pesa Message Reader (`practice.py`)
Extracts key transaction details from an M-Pesa confirmation SMS using only string methods and arithmetic:
- Parses the transaction code, recipient name, amount sent, new balance, and transaction cost.
- Computes the previous balance and transaction fee percentage.
- Outputs a formatted summary using f-strings (with support for pasting custom confirmation messages via `input()`).

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Run the programs (Python 3 required):**
   ```bash
   python shop.py
   python practice.py
   ```

---

## 📸 Output Screenshots

### `QN1 - QN22
