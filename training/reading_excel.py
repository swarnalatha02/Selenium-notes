import xlrd
path=r'C:\Users\Swarnalatha\PycharmProjects\selenium_training\files\test.xlsx'
workbook = xlrd.open_workbook(path)
worksheet = workbook.sheet_by_name("information")
rows=worksheet.get_rows()
print(rows)
for ele in rows:
    print(ele)
