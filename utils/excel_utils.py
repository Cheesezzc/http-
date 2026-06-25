import openpyxl
from config import EXCEL_FILE,SHEET_NAME

def read_excel(file_path=EXCEL_FILE,sheet_name=SHEET_NAME):
    
    workbook = openpyxl.load_workbook(file_path)
    worksheet = workbook[sheet_name]
    
    data=[]
    keys=[cell.value for cell in worksheet[2]] #从表的第二行拿到keys的值
    
    total_rows = 0
    matched_rows = 0
    for row in worksheet.iter_rows(min_row=3,values_only=True): #从第三行开始拿到数据
        total_rows += 1
        dict_data=dict(zip(keys,row))  #ZIP将key和value组合成字典
        is_true_value = dict_data.get('is_true', 'NOT_FOUND')
        
        # 支持大小写不敏感的判断
        if str(is_true_value).strip().upper() == 'TRUE': 
            matched_rows += 1
            data.append(dict_data)
    
    workbook.close()

    return data