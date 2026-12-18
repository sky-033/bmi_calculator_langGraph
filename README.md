# Sequential BMI Calculator (LangGraph)

Sequential (non-LLM) LangGraph workflow implementing the BMI Calculator example (up to the 26:00 mark of the tutorial).

## Workflow

`START` -> `calculate_bmi` -> `label_bmi` -> `END`

- **State (`BMIState`)**: `weight_kg`, `height_m`, `bmi`, `category`
- **`calculate_bmi`**: Computes `round(weight_kg / (height_m ** 2), 2)`
- **`label_bmi`**: Classifies BMI as `Underweight`, `Normal`, `Overweight`, or `Obese`

## Setup & Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python bmi_workflow.py
```

## Run Tests

```powershell
python -m unittest discover -v
```
