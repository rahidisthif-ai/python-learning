# Python Learning

Python class lessons converted from Colab notebooks (`.ipynb`) into clean VS Code packages.

## Requirements

- Python 3.10+ (3.11+ recommended for `math.cbrt`)
- VS Code (or any terminal)

## Project structure

```text
python-learning/
├── functions/              # Functions Class 2
├── math_modules/           # Math module lessons
├── operators/              # Operators lessons
├── assignments/            # Fill-in-the-blank practice
├── run_functions_class_2.py
├── run_math_modules.py
└── run_operators.py
```

## How to run (from project root)

Open a terminal in `python-learning`:

```powershell
cd C:\Users\DELL\Desktop\python-learning
```

### 1) Functions Class 2

Run **all** function examples:

```powershell
python run_functions_class_2.py
```

Or run **one topic** at a time:

```powershell
python functions\return_vs_print.py
python functions\multiple_returns.py
python functions\enumerate_demo.py
python functions\positional_args.py
python functions\default_args.py
python functions\variable_positional_args.py
python functions\variable_keyword_args.py
python functions\combined_args_kwargs.py
```

| File | Topic |
|------|--------|
| `return_vs_print.py` | `return` vs `print` |
| `multiple_returns.py` | List/tuple return + unpacking |
| `enumerate_demo.py` | `enumerate` |
| `positional_args.py` | Positional arguments |
| `default_args.py` | Default arguments |
| `variable_positional_args.py` | `*args` |
| `variable_keyword_args.py` | `**kwargs` |
| `combined_args_kwargs.py` | `*args` + `**kwargs` together |

Practice assignments (`*args` / `**kwargs` blanks):

```powershell
python assignments\args_kwargs_practice.py
```

1. Fill every `__________` blank  
2. Uncomment the example call under that assignment  
3. Run the file again  

---

### 2) Math Modules

Run **all** math demos (non-interactive):

```powershell
python run_math_modules.py
```

Or run **one topic**:

```powershell
python math_modules\basic_operations.py
python math_modules\rounding_and_remainder.py
python math_modules\trigonometry.py
python math_modules\logarithms_and_constants.py
python math_modules\geometry_and_combinatorics.py
python math_modules\number_checks_and_lists.py
python math_modules\applications.py
```

Interactive scientific calculator:

```powershell
python -m math_modules.scientific_calculator
```

| File | Topic |
|------|--------|
| `basic_operations.py` | sqrt, cbrt, factorial, gcd, lcm, pow |
| `rounding_and_remainder.py` | fabs, ceil, floor, round, fmod, divmod |
| `trigonometry.py` | sin/cos/tan, degrees ↔ radians |
| `logarithms_and_constants.py` | log10, log, exp, pi, e |
| `geometry_and_combinatorics.py` | dist, hypot, comb, perm |
| `number_checks_and_lists.py` | isfinite/isinf/isnan, prod, isqrt |
| `applications.py` | Compound interest, circle area |
| `scientific_calculator.py` | Menu calculator (needs input) |

---

### 3) Operators

Run **all** operator demos (non-interactive):

```powershell
python run_operators.py
```

Or run **one topic**:

```powershell
python operators\arithmetic_operators.py
python operators\assignment_operators.py
python operators\comparison_operators.py
python operators\logical_operators.py
python operators\bitwise_operators.py
python operators\identity_operators.py
python operators\membership_operators.py
python operators\mixed_operators.py
```

Interactive operators menu:

```powershell
python -m operators.operators_menu
```

| File | Topic |
|------|--------|
| `arithmetic_operators.py` | `+ - * / // % **` |
| `assignment_operators.py` | `+= -= *= /=` … |
| `comparison_operators.py` | `> < == >=` |
| `logical_operators.py` | `and` `or` `not` |
| `bitwise_operators.py` | `& \| ^ << >>` |
| `identity_operators.py` | `is` / `is not` |
| `membership_operators.py` | `in` / `not in` |
| `mixed_operators.py` | Calculator + grading |
| `operators_menu.py` | Menu (all operator types) |

---

## Run in VS Code

1. Open folder: `C:\Users\DELL\Desktop\python-learning`
2. Open any `.py` file
3. Click the **Run** button (top right), or press `F5` if a launch config is set
4. Or use the integrated terminal with the commands above

---

## Git identity (check / update)

### Check current values

```powershell
git config --global user.name
git config --global user.email
```

Your machine currently shows:

- **name:** `Samseerasamseera`
- **email:** `samshisam87@gmail.com`

### Update to your GitHub account

Replace with your real GitHub name and the email linked to GitHub:

```powershell
git config --global user.name "rahidisthif-ai"
git config --global user.email "YOUR_GITHUB_EMAIL@example.com"
```

### Verify again

```powershell
git config --global user.name
git config --global user.email
```

### Tip: check which email GitHub uses

1. GitHub → **Settings** → **Emails**
2. Use a verified email, or enable “Keep my email private” and use the `...@users.noreply.github.com` address GitHub shows there

---

## Push to GitHub (quick)

```powershell
cd C:\Users\DELL\Desktop\python-learning
git add .
git commit -m "Add Python class lessons and README"
git branch -M main
git checkout -b python-class-lessons
git remote add origin https://github.com/rahidisthif-ai/python-learning.git
git push -u origin python-class-lessons
git checkout main
git push -u origin main
```

Create the empty repo first at: https://github.com/new  
Owner: `rahidisthif-ai` · Name: `python-learning` · No README.

---

## Notes

- Always run commands from the **project root** (`python-learning`) so imports like `from functions...` work.
- Interactive files wait for keyboard input in the terminal.
- Assignments intentionally contain blanks (`__________`) until you complete them.
