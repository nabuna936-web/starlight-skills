"""Create or edit XLSX and audit formulas without pretending to calculate caches."""
import re
from support import *

def setcell(cell,value):
    if isinstance(value,dict):
        formula=text(value['formula'])
        if not re.fullmatch(r'=([A-Z]{1,3}[1-9][0-9]*|[0-9.]+|SUM|AVERAGE|MIN|MAX|COUNT|ROUND|[()+*/,: $-])+',formula):raise ValueError('Only simple local arithmetic and SUM/AVERAGE/MIN/MAX/COUNT/ROUND formulas supported')
        cell.value=formula
    else:
        cell.value=value
        if isinstance(value,str):cell.data_type='s'

def build(c,a):
    from openpyxl import Workbook,load_workbook
    from openpyxl.styles import Font,PatternFill
    from openpyxl.chart import BarChart,Reference
    if c.get('source'):
        source=Path(c['source'])
        if source.suffix.lower()!='.xlsx':raise ValueError('Use .xlsx; macro workbooks are not supported by this helper')
        wb=load_workbook(source)
    else:
        wb=Workbook();wb.remove(wb.active)
        for spec in c['sheets']:
            name=text(spec['name'])
            if len(name)>31 or re.search(r'[\\/*?:\[\]]',name) or name in wb.sheetnames:raise ValueError('Invalid or duplicate sheet name')
            ws=wb.create_sheet(name)
            for ri,row in enumerate(spec['rows'],1):
                for ci,value in enumerate(row,1):setcell(ws.cell(ri,ci),value)
            ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
            for cell in ws[1]:cell.font=Font(bold=True,color='FFFFFF');cell.fill=PatternFill('solid',fgColor='256659')
            for column in ws.columns:ws.column_dimensions[column[0].column_letter].width=24
            if spec.get('chart') and ws.max_row>=3 and ws.max_column>=2:
                chart=BarChart();chart.title=name;chart.add_data(Reference(ws,min_col=2,max_col=2,min_row=1,max_row=ws.max_row),titles_from_data=True);chart.set_categories(Reference(ws,min_col=1,min_row=2,max_row=ws.max_row));ws.add_chart(chart,'E2')
    for edit in c.get('edits',[]):setcell(wb[edit['sheet']][edit['cell']],edit['value'])
    errors=[];formulas=[]
    for ws in wb:
        for row in ws:
            for cell in row:
                if cell.data_type=='e':errors.append([ws.title,cell.coordinate,str(cell.value)])
                elif cell.data_type=='f':formulas.append([ws.title,cell.coordinate,cell.value,'not_computed'])
    out=newdir(a.output);wb.save(out/'workbook.xlsx')
    result={'sheets':wb.sheetnames,'formulas':formulas,'existing_errors':errors,'calculation':'not_computed; open in a spreadsheet engine and verify before delivery'}
    dump(out/'audit.json',result);report(out,'表格公式核对',[('工作表',len(wb.sheetnames)),('公式待重算',len(formulas)),('已有错误',len(errors))],['工作表','单元格','公式','状态'],formulas,'openpyxl 不计算公式。本报告不把未计算的缓存当作零，也不承诺所有公式已通过。')
    return result
if __name__=='__main__':cli(build)
