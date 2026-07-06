import openpyxl

def get_data():
      workbook =openpyxl.load_workbook("login_excel.xlsx")
      worksheet = workbook["Sheet1"]
      data=[]

      for row in worksheet.iter_rows(min_row=2,values_only=True):
            data.append(row)
      return data
