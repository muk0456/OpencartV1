import openpyxl
import os

path = os.path.abspath("testdata/Opencart_LoginData.xlsx")
if not os.path.exists("testdata"):
    os.makedirs("testdata")

wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = "Sheet1"

# Headers
sheet.cell(1, 1).value = "Email"
sheet.cell(1, 2).value = "Password"
sheet.cell(1, 3).value = "Expected"

# Data row 1 - the one we registered
sheet.cell(2, 1).value = "mukuldemo_2026_01@gmail.com"
sheet.cell(2, 2).value = "password123"
sheet.cell(2, 3).value = "Valid"

# Data row 2 - invalid
sheet.cell(3, 1).value = "ihopedoesnotexist123@gmail.com"
sheet.cell(3, 2).value = "wrongpass"
sheet.cell(3, 3).value = "Invalid"

wb.save(path)
print(f"Excel file created at {path}")
