"""Create or conservatively edit Word documents and report cross-run replacements."""
from support import *

def paragraphs(document):
    yield from document.paragraphs
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:yield from cell.paragraphs

def build(c,a):
    from docx import Document
    from docx.shared import Pt,RGBColor
    doc=Document(c['source']) if c.get('source') else Document()
    if not c.get('source'):
        doc.add_heading(text(c['title']),0)
        doc.styles['Normal'].font.name='Calibri';doc.styles['Normal'].font.size=Pt(11)
        for section in c.get('sections',[]):
            doc.add_heading(text(section['heading']),1)
            for value in section.get('paragraphs',[]):doc.add_paragraph(text(value))
            for value in section.get('bullets',[]):doc.add_paragraph(text(value),style='List Bullet')
            if section.get('table'):
                data=section['table'];width=len(data[0])
                if not width or any(len(row)!=width for row in data):raise ValueError('Table rows must have equal width')
                table=doc.add_table(rows=0,cols=width);table.style='Light Shading Accent 1'
                for row in data:
                    cells=table.add_row().cells
                    for cell,value in zip(cells,row):cell.text=str(value)
    changes=[];skipped=[]
    for change in c.get('replacements',[]):
        old=text(change['old']);new=str(change['new']);count=0
        for i,p in enumerate(paragraphs(doc)):
            if old in p.text and not any(old in run.text for run in p.runs):skipped.append({'paragraph':i,'reason':'match spans runs; manual styled edit required'})
            for run in p.runs:
                count+=run.text.count(old);run.text=run.text.replace(old,new)
        changes.append({'old':old,'count':count})
    out=newdir(a.output);doc.save(out/'document.docx')
    contents=[p.text for p in paragraphs(doc)]
    put(out/'text-preview.md','\n\n'.join(contents))
    result={'paragraphs':len(contents),'tables':len(doc.tables),'changes':changes,'skipped':skipped,'visual_review':'required; text preview is not a rendered Word page'}
    dump(out/'report.json',result);report(out,'Word 文档交付核对',[('段落',len(contents)),('表格',len(doc.tables)),('待人工替换',len(skipped))],['位置','内容'],[[i+1,v] for i,v in enumerate(contents)],'保留原文件；跨文本运行的替换不强行合并格式。修订、批注、页眉页脚编辑需单独处理并视觉复核。')
    return result
if __name__=='__main__':cli(build)
