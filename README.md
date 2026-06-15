# Unit Converter

A Python desktop app for converting between common units across 8 categories — built with CustomTkinter and a clean separation between logic and UI.

---

## Project Structure

| File | Purpose |
|------|---------|
| `units.py` | All unit lists and conversion factor dicts |
| `helpers.py` | `find_the_category_of_unit()` — maps a unit string to its category |
| `converter.py` | `Converter` class — validates input and runs the conversion |
| `main.py` | CustomTkinter front-end — all UI code lives here |

---

## Requirements

- Python 3.10+ (required for `match/case`)
- customtkinter

---

## Installation

```bash
# 1. Clone the project
git clone https://github.com/yourname/unit-converter.git
cd unit-converter

# 2. Install the dependency
pip install customtkinter

# 3. Run
python main.py
```

---

## How to Use

1. Select a category from the left sidebar
2. Choose the **From** unit in the left dropdown
3. Choose the **To** unit in the right dropdown
4. Type a number and press **Enter** or click **Convert**
5. Click **⇄ Swap** to instantly reverse the direction

---

## How the Conversion Works

Every category except temperature uses the same two-step formula:

```python
result = value * to_base[from_unit] / to_base[to_unit]
```

First the value is brought to the base unit (e.g. meters for length), then converted to the target. One formula covers every pair.

**Temperature** is the exception — it uses offset formulas, not just multiplication. The value goes to Celsius first via a lambda, then from Celsius to the target via a second lambda.

---

## How to Add a New Unit

1. Add the unit name to the relevant list in `units.py`
2. Add its conversion factor to the matching dict in `units.py`
3. Done — the GUI and converter pick it up automatically

> To add a whole new category: add a list + dict in `units.py`, a new `case` in `converter.py`, and a new entry in the `CATEGORIES` dict in `main.py`.

---

## What You Learn Building This

### 1. Separation of concerns
The conversion math lives entirely in `units.py` and `converter.py` — the GUI never touches a formula. This is the Model-View pattern. You can change the UI without breaking the logic, or add a CLI without touching the GUI.

### 2. Base-unit conversion pattern
Instead of writing a formula for every possible unit pair (hundreds of combinations), all conversions go through a base unit. This reduces N² formulas down to N lookups — one number per unit, one formula for everything.

### 3. Dictionaries as lookup tables
Each conversion dict maps a unit name to its multiplier. This replaces long `if/elif` chains with a single dict lookup — faster to write, easier to read, and trivial to extend.

### 4. Lambda functions for non-linear conversions
Temperature can't use the multiply/divide pattern because Celsius, Fahrenheit, and Kelvin have different zero points. Storing lambdas in the dict instead of numbers is a clean Python trick that handles this neatly:

```python
to_celsius = {
    "fahrenheit": lambda x: (x - 32) * 5 / 9,
    "kelvin":     lambda x: x - 273.15,
}
```

### 5. match/case — structural pattern matching
The `Converter` class uses Python 3.10+ `match/case` to route each conversion to the right dict. Cleaner than a chain of `if/elif` and worth knowing as a modern Python feature.

### 6. Input validation and exceptions
`Converter.run()` validates that both units exist and belong to the same category before doing any math. Raising exceptions with clear messages keeps the logic clean — the GUI catches them and displays them without duplicating any logic.

### 7. Building a GUI with CustomTkinter
The front-end shows how to structure a multi-panel desktop app: sidebar navigation, dynamic dropdowns that update per category, two-way conversion, and a swap button — patterns that appear in almost every desktop app.

---

## License

MIT — free to use, modify, and distribute.