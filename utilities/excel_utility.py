import xlrd

def read_excel(path, sheetname):
    workbook = xlrd.open_workbook(path)                     ## book obj
    worksheet = workbook.sheet_by_name(sheetname)           ## sheet obj
    rows = worksheet.get_rows()                             ## gen obj
    header = next(rows)

    d = {}
    for ele in rows:
        d[ele[0].value] =  ele[1].value

    return d
