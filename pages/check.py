from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

environment = "qa"
filename = "createuser.xlsx"

excel_file = (
        PROJECT_ROOT
        / "test_data"
        / "data_ui"
        / environment
        / filename
    )
print(excel_file)