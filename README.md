# Smart Calculator

A modern, professional **Smart Calculator** web application built with **Python** and **Streamlit**.  
It converts a basic Python calculator (add, subtract, multiply, divide) into a clean, interactive dark-themed dashboard with validation, error handling, and calculation history.

## Features

- **Core operations:** Addition (+), Subtraction (-), Multiplication (×), Division (÷)
- **Modern UI:** Dark navy theme with purple/blue gradient accents, rounded cards, and responsive layout
- **OOP logic:** Calculation logic is encapsulated in a `Calculator` class
- **Input validation:** Friendly messages for missing/invalid inputs and unsupported operations
- **Safe error handling:** Division by zero and unexpected errors are handled gracefully (no raw tracebacks shown to users)
- **Calculation history:** Stores recent successful calculations in Streamlit session state
- **Session controls:** Clear inputs and clear history actions
- **Decimal support:** Works with integers and decimal numbers

## Project Structure

```text
smart_calculator/
│
├── app.py                     # Main Streamlit entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .gitignore                 # Git ignore rules
│
├── .streamlit/
│   └── config.toml            # Streamlit theme configuration
│
├── calculator/
│   ├── __init__.py
│   └── operations.py          # Calculator class and operation logic
│
├── components/
│   ├── __init__.py
│   ├── header.py              # Header UI
│   ├── calculator_ui.py       # Inputs, operation buttons, result card
│   └── history.py             # History panel UI
│
├── utils/
│   ├── __init__.py
│   ├── validators.py          # Input validation and custom validation errors
│   └── formatters.py          # Number/expression/history formatting
│
└── assets/
    └── style.css              # Custom CSS styling
```

## Requirements

- **Python:** 3.10+ (tested with Python 3.14)
- **pip:** Python package manager
- **OS:** Windows, macOS, or Linux

## Installation & Run (Step by Step)

### 1. Open the project in VS Code
1. Open VS Code.
2. Click **File > Open Folder...**
3. Select the project folder:
   `D:\AI-Saylani\Smart calculator`

### 2. Open a terminal in VS Code
- Use **Terminal > New Terminal** (PowerShell is fine on Windows).

### 3. (Recommended) Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

> If PowerShell blocks activation, run this once in PowerShell (current user) and try again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit app
```bash
streamlit run app.py
```

### 6. Open the app in your browser
- Streamlit will show a local URL (usually `http://localhost:8501`).
- Open that URL if it does not open automatically.

## How to Use

1. Enter a value in **First Number**.
2. Enter a value in **Second Number**.
3. Click one operation button: **Add**, **Subtract**, **Multiply**, or **Divide**.
4. Click **Calculate Result**.
5. View the result card (expression + final answer).
6. Check the **Calculation History** panel for recent calculations.
7. Use **Clear Inputs** to reset input fields, or **Clear History** to remove saved session history.

## Testing Instructions (Manual)

Run the app and verify the following cases:

| Operation      | Input        | Expected Result |
|----------------|--------------|-----------------|
| Addition       | `10 + 5`     | `15`            |
| Subtraction    | `10 - 5`     | `5`             |
| Multiplication | `10 × 5`     | `50`            |
| Division       | `10 ÷ 5`     | `2`             |
| Division       | `10 ÷ 0`     | Error message: `Cannot divide by zero. Please enter a non-zero second number.` |
| Decimal        | `2.5 + 1.5`  | `4`             |

### Additional checks (recommended)
- **Negative numbers:** `-5 + 2 = -3`
- **Decimal precision:** `0.1 + 0.2 = 0.3` (displayed cleanly)
- **Empty/invalid input:** shows a friendly validation message
- **History behavior:** successful calculations appear at the top; **Clear History** empties the list
- **Responsive layout:** resize browser window to confirm mobile-friendly stacking

## Commands to Run in VS Code (Quick Reference)

```powershell
# From the project root: D:\AI-Saylani\Smart calculator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Notes

- Calculation history is stored in **Streamlit session state**, so it remains available during the current app session.
- The core math logic is separated from the UI for better maintainability and reuse.
- The app uses a custom CSS file (`assets/style.css`) and Streamlit theme config (`.streamlit/config.toml`) for a premium dark UI.

## Troubleshooting

- **`streamlit` command not found:** Make sure your virtual environment is activated and dependencies are installed.
- **Port already in use:** Run `streamlit run app.py --server.port 8502`.
- **PowerShell activation error:** Use `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and retry activation.
- **Styles not updating:** Stop the app and rerun `streamlit run app.py`.
