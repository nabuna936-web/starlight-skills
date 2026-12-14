"""Build editable PPTX slides with source notes and an overflow review list."""
from support import *

def build(c,a):
    from pptx import Presentation
    from pptx.util import Inches,Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    slides=c['slides']
    if not isinstance(slides,list) or not 1<=len(slides)<=60:raise ValueError('Provide 1..60 slides')
    deck=Presentation();deck.slide_width=Inches(13.333);deck.slide_height=Inches(7.5)
    theme=c.get('theme','stellar');palette={'stellar':('F7F3E8','203A4D','138572'),'neutral':('FFFFFF','202020','355677'),'sakura':('FFF7FA','432C44','96576F')}
    if theme not in palette:raise ValueError('Unknown theme')
    bg,ink,accent=palette[theme];warnings=[];rows=[]
    for index,spec in enumerate(slides):
        title=text(spec['title']);bullets=spec.get('bullets',[])
        if len(bullets)>5:raise ValueError('At most5 bullet points per slide; split the slide before generating')
        slide=deck.slides.add_slide(deck.slide_layouts[6]);slide.background.fill.solid();slide.background.fill.fore_color.rgb=RGBColor.from_string(bg)
        def box(x,y,w,h,value,size,color):
            shape=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));frame=shape.text_frame;frame.word_wrap=True
            for pi,line in enumerate(value.split('\n')):
                p=frame.paragraphs[0] if pi==0 else frame.add_paragraph();p.text=line;p.font.name='Microsoft YaHei';p.font.size=Pt(size);p.font.color.rgb=RGBColor.from_string(color)
            return shape
        box(.65,.55,11.8,1.15,title,32,ink)
        if len(title)>40:warnings.append([index+1,'标题过长，需视觉检查'])
        for bi,value in enumerate(bullets):
            value=text(value);box(.9,2.0+bi*.8,11.4,.72,value,23,ink)
            if len(value)>60:warnings.append([index+1,'要点较长，需视觉检查'])
        if theme!='neutral':
            star=slide.shapes.add_shape(MSO_SHAPE.STAR_5_POINT,Inches(12),Inches(.3),Inches(.5),Inches(.5));star.fill.solid();star.fill.fore_color.rgb=RGBColor.from_string(accent);star.line.fill.background()
        source=spec.get('source','来源待补充');box(.65,6.8,11.6,.4,str(source)+'  |  '+str(index+1),10,ink)
        slide.notes_slide.notes_text_frame.text=str(spec.get('notes',''))+'\n来源：'+str(source)
        rows.append([index+1,title,source])
    out=newdir(a.output);deck.save(out/'slides.pptx')
    dump(out/'report.json',{'slides':len(slides),'warnings':warnings,'rendered':False})
    put(out/'SPEAKER-NOTES.md','\n\n'.join(f'## {i+1}. {s["title"]}\n\n{s.get("notes", "讲解备注待补充")}' for i,s in enumerate(slides)))
    report(out,'演示文稿故事板',[('页数',len(slides)),('待复核',len(warnings))],['页','标题','来源'],rows,'PPTX 元素可编辑。字符数量检查只是提示，未进行 PowerPoint 渲染；交付前逐页视觉复核。')
    return {'slides':len(slides),'warnings':warnings,'rendered':False}
if __name__=='__main__':cli(build)
