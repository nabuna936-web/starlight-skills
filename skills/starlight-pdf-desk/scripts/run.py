"""Create, extract, merge, select or rotate PDFs with page provenance."""
from support import *

def build(c,a):
    from pypdf import PdfReader,PdfWriter
    op=c['operation'];valid={'create','extract','merge','select','rotate'}
    if op not in valid:raise ValueError('Unsupported PDF operation')
    provenance=[];extracted=[];writer=PdfWriter()
    if op=='create':
        title=text(c['title']);paragraphs=[text(v) for v in c['paragraphs']]
        if not paragraphs:raise ValueError('Provide paragraphs')
    else:
        sources=c['sources']
        if not isinstance(sources,list) or not sources:raise ValueError('Provide PDF paths')
        readers=[PdfReader(Path(p)) for p in sources]
        if any(r.is_encrypted for r in readers):raise ValueError('Encrypted PDF: decrypt an authorized copy first; passwords are not accepted in JSON')
        if op in ('select','rotate','extract') and len(readers)!=1:raise ValueError('This operation takes exactly one source')
        for si,reader in enumerate(readers):
            pages=c.get('pages',list(range(1,len(reader.pages)+1))) if op=='select' else list(range(1,len(reader.pages)+1))
            for number in pages:
                if isinstance(number,bool) or not isinstance(number,int) or not 1<=number<=len(reader.pages):raise ValueError('Page numbers are 1-based and must exist')
                page=reader.pages[number-1]
                if op=='rotate':
                    angle=c.get('degrees',90)
                    if angle not in (90,180,270):raise ValueError('Rotation must be 90,180,270')
                    page.rotate(angle)
                if op=='extract':extracted.append({'source':Path(sources[si]).name,'page':number,'text':page.extract_text() or ''})
                else:writer.add_page(page)
                provenance.append([len(provenance)+1,Path(sources[si]).name,number])
    out=newdir(a.output)
    if op=='create':
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.cidfonts import UnicodeCIDFont
        from html import escape
        pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
        style=ParagraphStyle('body',fontName='STSong-Light',fontSize=12,leading=20)
        story=[Paragraph(escape(title),ParagraphStyle('title',parent=style,fontSize=22,leading=30)),Spacer(1,20)]
        for value in paragraphs:story.extend([Paragraph(escape(value).replace('\n','<br/>'),style),Spacer(1,12)])
        SimpleDocTemplate(str(out/'document.pdf')).build(story)
        provenance=[[i+1,'generated',i+1] for i in range(len(PdfReader(out/'document.pdf').pages))]
    elif op=='extract':
        dump(out/'pages.json',extracted)
        put(out/'text.md','\n\n'.join(f'## {v["source"]} / 第{v["page"]}页\n\n{v["text"] or "[没有可提取文字，可能需要 OCR]"}' for v in extracted))
    else:
        with (out/'document.pdf').open('wb') as f:writer.write(f)
    result={'operation':op,'page_map':provenance,'empty_text_pages':[v['page'] for v in extracted if not v['text'].strip()],'ocr_executed':False}
    dump(out/'report.json',result);report(out,'PDF 页面轨迹',[('处理页数',len(provenance)),('无文字页',len(result['empty_text_pages']))],['输出顺序','来源文件','来源页码'],provenance,'原文件不覆盖；扫描件提取为空不代表内容为空。本助手不执行 OCR。')
    return result
if __name__=='__main__':cli(build)
