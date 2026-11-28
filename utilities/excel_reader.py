from openpyxl import load_workbook


def read_excel_data(file_path):

    workbook = load_workbook(
        filename=file_path,
        data_only=True,
        read_only=True
    )

    sheet = workbook["Sheet1"]
    # Read column names from the first row
    headers = []

    for cell in sheet[1]:
        headers.append(cell.value)

    # Remove any extra spaces from column names
    headers = [header.strip() if isinstance(header, str)    else header       for header in headers]

    data = []

    # Read data starting from the second row
    for row in sheet.iter_rows(min_row=2, values_only=True):
        # Skip completely empty rows
        if all(value is None for value in row):
            continue

        user_data = {}

        for index in range(len(headers)):
            column_name = headers[index]
            cell_value = row[index]
            user_data[column_name] = cell_value

        data.append(user_data)

    workbook.close()

    return data # returned as List[{dict}, {dict}, {dict}....]
#=======================================================================================================
# from pathlib import Path
# PROJECT_ROOT = Path(__file__).resolve().parents[1]
# EXCEL_FILE = PROJECT_ROOT/"test_data"/"data_ui"/"createuser.xlsx"
# for x in read_excel_data(EXCEL_FILE):
#     print(x)
