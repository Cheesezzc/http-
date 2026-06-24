import openpyxl
from config import EXCEL_FILE,SHEET_NAME

def read_excel(file_path=EXCEL_FILE,sheet_name=SHEET_NAME):

    workbook = openpyxl.load_workbook(file_path)

    worksheet = workbook[sheet_name]

    data=[]

    keys=[cell.value for cell in worksheet[2]] #从表的第二行拿到keys的值

    for row in worksheet.iter_rows(min_row=3,values_only=True): #从第三行开始拿到数据
        dict_data=dict(zip(keys,row))  #ZIP将key和value组合成字典
        if dict_data['is_ture']=='TURE': #如果是否执行为否，跳过
         data.append(dict_data)

    workbook.close()

    return data