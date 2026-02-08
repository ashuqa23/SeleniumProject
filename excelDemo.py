import openpyxl
book = openpyxl.load_workbook("C:/Users/ashus/Downloads/PythonDemo.xlsx")
sheet = book.active
cell = sheet.cell(row=1, column=1)
print(cell.value)
sheet.cell(row =4,column=4).value = "Selenium with python"
print(sheet.max_row)
print(sheet.max_column)
print(sheet.cell(row=4,column=4).value)
Dict={}
for i in range(1,sheet.max_row+1):
    if sheet.cell(row=1,column=i).value == "firstname":
     for j in range(1,sheet.max_column+1):
     # print(sheet.cell(row=i,column=j).value)
      Dict[sheet.cell(row=1,column=j).value] = sheet.cell(row=i,column=j).value
print(Dict)
