#!/usr/bin/env python3
"""CLARiTy talk — declarative slide engine.
Every primitive draws to PPTX *and* records an op; a PIL previewer replays the
ops so the deck can be visually QA'd without LibreOffice."""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
import matplotlib.font_manager as fm

# ---------------- brand ----------------
NAVY='17406D'; BLUE='0F6FC6'; CYAN='009DD9'; TEAL='0BD0D9'; TEALG='10CF9B'
GREEN='7CCA62'; OLIVE='A5C249'; ORANGE='F49100'; LBLUE='DBEFF9'; GREY='595959'
C33='2E6FB0'; C34='F0A93B'; C43='1FA98C'; C44='E0631F'; WHITE='FFFFFF'; INK='222222'
FONT='Arial'; SW,SH=13.333,7.5
ASSET='assets/logos'; FM='figs/manuscript'; FG='figs/gen'
CLARITY_LOGO=f'{ASSET}/image2.jpg'; SCHMIDT_LOGO=f'{ASSET}/image1.png'
def rgb(h): return RGBColor.from_string(h)

# ---------------- recording ----------------
SLIDE_OPS=[]; CUR=None
def new_slide(prs):
    global CUR
    s=prs.slides.add_slide(prs.slide_layouts[6])
    CUR=[]; SLIDE_OPS.append(CUR)
    return s

# ---------------- pptx primitives (+record) ----------------
def add_rect(slide,x,y,w,h,fill,line=None,lw=1.0,round=False):
    shp=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if round else MSO_SHAPE.RECTANGLE,
                               Inches(x),Inches(y),Inches(w),Inches(h))
    if round:
        try: shp.adjustments[0]=0.06
        except Exception: pass
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb=rgb(fill)
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb=rgb(line); shp.line.width=Pt(lw)
    shp.shadow.inherit=False
    CUR.append(('rect',x,y,w,h,fill,line,lw,round))
    return shp

def _emit_paragraphs(tf,blocks,size,color,bold,align,valign,ls):
    tf.word_wrap=True; tf.auto_size=MSO_AUTO_SIZE.NONE; tf.vertical_anchor=valign
    tf.margin_left=Inches(0.05); tf.margin_right=Inches(0.05)
    tf.margin_top=Inches(0.02); tf.margin_bottom=Inches(0.02)
    first=True
    for blk in blocks:
        p=tf.paragraphs[0] if first else tf.add_paragraph(); first=False
        p.alignment=align
        if ls: p.line_spacing=ls
        if blk.get('space_before') is not None: p.space_before=Pt(blk['space_before'])
        if blk.get('space_after') is not None: p.space_after=Pt(blk['space_after'])
        runs=blk.get('runs',[{'t':blk.get('text','')}])
        for r in runs:
            run=p.add_run(); run.text=r['t']
            run.font.size=Pt(r.get('size',size)); run.font.name=FONT
            run.font.bold=r.get('bold',bold); run.font.italic=r.get('italic',False)
            run.font.color.rgb=rgb(r.get('color',color))

def add_text(slide,x,y,w,h,blocks,size=16,color=INK,bold=False,
             align=PP_ALIGN.LEFT,valign=MSO_ANCHOR.TOP,ls=1.0):
    tb=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    _emit_paragraphs(tb.text_frame,blocks,size,color,bold,align,valign,ls)
    CUR.append(('text',x,y,w,h,blocks,size,color,bold,align,valign,ls))
    return tb

def add_image(slide,x,y,w,h,path,valign='middle',halign='center'):
    iw,ih=Image.open(path).size; ar=iw/ih; bar=w/h
    if ar>bar: nw,nh=w,w/ar
    else: nh,nw=h,h*ar
    nx=x+{'left':0,'center':(w-nw)/2,'right':w-nw}[halign]
    ny=y+{'top':0,'middle':(h-nh)/2,'bottom':h-nh}[valign]
    slide.shapes.add_picture(path,Inches(nx),Inches(ny),Inches(nw),Inches(nh))
    CUR.append(('image',nx,ny,nw,nh,path))
    return (nx,ny,nw,nh)

# ---------------- chrome ----------------
SHORT='Soil carbon responses to land-use change in Brazil  ·  CLARiTy'
def content_slide(prs,page,total,kicker,title):
    s=new_slide(prs)
    add_rect(s,0,0,0.22,SH,NAVY)
    if kicker:
        add_text(s,0.62,0.30,11.5,0.34,[{'runs':[{'t':kicker.upper(),'size':13,'bold':True,'color':ORANGE}]}],
                 valign=MSO_ANCHOR.MIDDLE)
    add_text(s,0.6,0.62,12.3,0.95,[{'runs':[{'t':title,'size':26,'bold':True,'color':NAVY}]}])
    add_rect(s,0.64,1.52,3.4,0.055,CYAN)
    add_rect(s,0.6,7.06,12.13,0.014,'D9D9D9')
    add_image(s,0.62,7.13,1.5,0.3,CLARITY_LOGO,halign='left')
    add_text(s,3.6,7.10,6.6,0.32,[{'runs':[{'t':SHORT,'size':9,'color':GREY,'italic':True}]}],
             align=PP_ALIGN.CENTER,valign=MSO_ANCHOR.MIDDLE)
    add_text(s,11.3,7.10,1.4,0.32,[{'runs':[{'t':f'{page} / {total}','size':10,'color':GREY,'bold':True}]}],
             align=PP_ALIGN.RIGHT,valign=MSO_ANCHOR.MIDDLE)
    return s

def bullets(items):
    blks=[]
    for it in items:
        if isinstance(it,tuple): txt,lvl=it[0],it[1]; extra=it[2] if len(it)>2 else {}
        else: txt,lvl,extra=it,0,{}
        sz=extra.get('size',17 if lvl==0 else 14.5)
        mark='▸  ' if lvl==0 else '–  '
        runs=[{'t':mark,'size':sz,'bold':True,'color':extra.get('mark',CYAN if lvl==0 else TEALG)}]
        if extra.get('lead'): runs.append({'t':extra['lead'],'size':sz,'bold':True,'color':extra.get('leadcolor',NAVY)})
        runs.append({'t':txt,'size':sz,'color':extra.get('color',INK if lvl==0 else GREY),'bold':extra.get('bold',False)})
        blks.append({'runs':runs,'space_after':extra.get('space_after',8),'space_before':extra.get('space_before',0)})
    return blks

# =========================================================
# PIL PREVIEW
# =========================================================
PX=100  # px per inch
def _font(size,bold):
    name='DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    try: path=fm.findfont(fm.FontProperties(family='DejaVu Sans',weight='bold' if bold else 'normal'))
    except Exception: path=name
    return ImageFont.truetype(path,max(6,int(size*PX/72)))

def _wrap_runs(draw,runs,maxw):
    """inline layout of runs into lines: returns list of lines, each list of (text,font,color,bold,size)"""
    lines=[[]]; x=0
    for r in runs:
        f=_font(r.get('size',16),r.get('bold',False)); col='#'+r.get('color',INK)
        for i,word in enumerate(r['t'].split(' ')):
            w=word+('' if i==len(r['t'].split(' '))-1 else ' ')
            if not w: continue
            wd=draw.textlength(w,font=f)
            if x+wd>maxw and x>0:
                lines.append([]); x=0
            lines[-1].append((w,f,col)); x+=wd
    return lines

def render_preview(ops_per_slide,out='figs/deck_preview'):
    os.makedirs(out,exist_ok=True); paths=[]
    W,H=int(SW*PX),int(SH*PX)
    for idx,ops in enumerate(ops_per_slide,1):
        img=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(img)
        for op in ops:
            k=op[0]
            if k=='rect':
                _,x,y,w,h,fill,line,lw,rnd=op
                xy=[x*PX,y*PX,(x+w)*PX,(y+h)*PX]
                d.rectangle(xy,fill=('#'+fill) if fill else None,
                            outline=('#'+line) if line else None,width=max(1,int(lw)))
            elif k=='image':
                _,x,y,w,h,path=op
                im=Image.open(path).convert('RGB').resize((max(1,int(w*PX)),max(1,int(h*PX))))
                img.paste(im,(int(x*PX),int(y*PX)))
            elif k=='text':
                _,x,y,w,h,blocks,size,color,bold,align,valign,ls=op
                bx,by,bw,bh=x*PX,y*PX,w*PX,h*PX
                # measure
                rendered=[]
                for blk in blocks:
                    runs=blk.get('runs',[{'t':blk.get('text',''),'size':size,'color':color,'bold':bold}])
                    lines=_wrap_runs(d,runs,bw)
                    lh=max((f.size for ln in lines for _,f,_ in ln),default=int(size*PX/72))*1.18*ls
                    rendered.append((lines,lh,blk.get('space_after',0)*PX/72,blk.get('space_before',0)*PX/72))
                total=sum(len(l)*lh+sa+sb for l,lh,sa,sb in rendered)
                cy=by+(0 if valign==MSO_ANCHOR.TOP else (bh-total)/2 if valign==MSO_ANCHOR.MIDDLE else bh-total)
                for lines,lh,sa,sb in rendered:
                    cy+=sb
                    for ln in lines:
                        lw_px=sum(d.textlength(t,font=f) for t,f,_ in ln)
                        cx=bx+(0 if align==PP_ALIGN.LEFT else (bw-lw_px)/2 if align==PP_ALIGN.CENTER else bw-lw_px)
                        for t,f,col in ln:
                            d.text((cx,cy),t,font=f,fill=col); cx+=d.textlength(t,font=f)
                        cy+=lh
                    cy+=sa
        p=f'{out}/slide_{idx:02d}.png'; img.save(p); paths.append(p)
    return paths

def contact_sheet(paths,out='figs/deck_contact.png',cols=2,scale=0.5):
    ims=[Image.open(p) for p in paths]
    w=int(ims[0].width*scale); h=int(ims[0].height*scale)
    ims=[i.resize((w,h)) for i in ims]
    rows=(len(ims)+cols-1)//cols; pad=14
    sheet=Image.new('RGB',(cols*w+(cols+1)*pad,rows*h+(rows+1)*pad),'#cccccc')
    d=ImageDraw.Draw(sheet)
    for i,im in enumerate(ims):
        r,c=divmod(i,cols); x=pad+c*(w+pad); y=pad+r*(h+pad)
        sheet.paste(im,(x,y)); d.rectangle([x,y,x+w,y+h],outline='#888',width=1)
        d.text((x+4,y+2),f'{i+1}',fill='red',font=_font(16,True))
    sheet.save(out); return out
