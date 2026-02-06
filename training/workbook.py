from openpyxl import Workbook
workbook = Workbook()
worksheet = workbook.active
worksheet.title='information'
worksheet['A1'].value='Name'
worksheet['B1'].value='Place'
worksheet['C1'].value='Email'
worksheet['D1'].value='Phone'
data_list=[
    ['shayam','bangalore','shya@gmail.com',89456321456],
    ['preethi','mumbai','preethi@gmail.com',8945321545]
]
for data in data_list:
    worksheet.append(data)
    workbook.save(r'C:\Users\Swarnalatha\PycharmProjects\selenium_training\files\test.xlsx')
