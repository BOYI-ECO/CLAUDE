#!/usr/bin/env python3
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import deck as D
from deck import (add_rect, add_text, add_image, content_slide, bullets, new_slide,
                  NAVY,BLUE,CYAN,TEAL,TEALG,GREEN,OLIVE,ORANGE,LBLUE,GREY,INK,WHITE,
                  C33,C34,C43,C44, CLARITY_LOGO, SCHMIDT_LOGO, FM, FG, SH, SW)

prs=Presentation(); prs.slide_width=Inches(SW); prs.slide_height=Inches(SH)
TOTAL=13

def chip(s,x,y,w,text,fill=LBLUE,tc=NAVY):
    add_rect(s,x,y,w,0.42,fill,round=True)
    add_text(s,x,y,w,0.42,[{'runs':[{'t':text,'size':12.5,'bold':True,'color':tc}]}],
             align=PP_ALIGN.CENTER,valign=MSO_ANCHOR.MIDDLE)

def callout(s,x,y,w,h,text,accent=ORANGE,fill='FFF6E9',tc='B5651D',size=14.5,bold=True):
    add_rect(s,x,y,w,h,fill,round=True)
    add_rect(s,x,y,0.09,h,accent)
    add_text(s,x+0.25,y,w-0.4,h,[{'runs':[{'t':text,'size':size,'bold':bold,'color':tc}]}],
             valign=MSO_ANCHOR.MIDDLE,ls=1.02)

def body(s,x,y,w,h,items,ls=1.06):
    add_text(s,x,y,w,h,bullets(items),valign=MSO_ANCHOR.TOP,ls=ls)

# ============ 1. TITLE ============
s=new_slide(prs)
add_rect(s,0,0,0.22,SH,NAVY)
add_rect(s,0,6.95,SW,0.55,NAVY)
add_image(s,0.6,0.55,2.9,1.25,CLARITY_LOGO,halign='left')
add_text(s,0.62,2.05,12,0.4,[{'runs':[{'t':'CLARiTy  ·  Virtual Institute for the Carbon Cycle','size':15,'bold':True,'color':TEALG}]}])
add_text(s,0.6,2.5,12.2,2.1,[
    {'runs':[{'t':'Constraining soil-carbon responses to','size':33,'bold':True,'color':NAVY}]},
    {'runs':[{'t':'land-use change in Brazil','size':33,'bold':True,'color':NAVY}]},
    {'runs':[{'t':'through meta-analysis & process-based modelling','size':23,'bold':True,'color':CYAN}],'space_before':6}],
    ls=1.02)
add_rect(s,0.64,4.78,3.6,0.06,ORANGE)
add_text(s,0.6,4.95,12,0.5,[{'runs':[
    {'t':'Linking a Brazil-wide meta-analysis ','size':15,'color':GREY},
    {'t':'(MetaCRF)','size':15,'bold':True,'color':BLUE},
    {'t':' to spatial soil-carbon turnover in ORCHIDEE ','size':15,'color':GREY},
    {'t':'(SpatialTau)','size':15,'bold':True,'color':ORANGE}]}])
add_text(s,0.6,5.65,12,0.5,[{'runs':[
    {'t':'Bo Yi','size':19,'bold':True,'color':NAVY},
    {'t':'   —   LSCE / IPSL  (CEA · CNRS · UVSQ)','size':15,'color':INK}]}])
add_text(s,0.6,6.25,12,0.4,[{'runs':[
    {'t':'Annual General & Challenge Meeting  ·  Exeter, 8–10 June 2026  ·  Challenge 3: EO data integration into models',
     'size':13,'color':GREY,'italic':True}]}])
add_text(s,0.62,6.97,7,0.5,[{'runs':[{'t':'Funded by Schmidt Sciences  ·  Virtual Institute for the Carbon Cycle (VICC)','size':12,'bold':True,'color':WHITE}]}],valign=MSO_ANCHOR.MIDDLE)
add_image(s,10.7,7.0,2.1,0.48,SCHMIDT_LOGO,halign='right')

# ============ 2. MOTIVATION ============
s=content_slide(prs,2,TOTAL,'Background · 1','Land-use change: the carbon budget’s biggest uncertainty')
add_image(s,7.0,1.85,5.9,4.0,f'{FG}/bg_budget.png',halign='center',valign='top')
body(s,0.6,1.9,6.2,4.0,[
 ('emissions ≈ 1.1 GtC yr⁻¹, but ±0.7 GtC yr⁻¹ across bookkeeping models (~60%)',0,{'lead':'Land-use CO₂ '}),
 ('soils store ~2× the carbon of the atmosphere; SOC is the slow, poorly-constrained pool',0,{'lead':'A huge pool: '}),
 ('models represent post-conversion SOC change with simple carbon response functions (CRF) / turnover times',0,{'lead':'How models cope: '}),
 ('these CRFs are generic — weakly calibrated and rarely resolved by crop or ecosystem type',0,{'lead':'The weakness: '}),
])
callout(s,0.6,6.0,6.2,0.95,'Better SOC response functions ⇒ a tighter land-use flux — the core aim of CLARiTy.',accent=ORANGE)

# ============ 3. C3 vs C4 GAP ============
s=content_slide(prs,3,TOTAL,'Background · 2','A missing distinction in models: C₃ vs C₄ systems')
add_image(s,6.7,1.8,6.2,4.6,f'{FG}/bg_c3c4.png',halign='center',valign='top')
body(s,0.6,1.9,6.0,4.2,[
 ('the world’s most dynamic agricultural frontier — Cerrado & Amazon fringe',0,{'lead':'Brazil: '}),
 ('soybean (C₃) and sugarcane / tropical pastures (C₄), largely over former pasture',0,{'lead':'Expansion by '}),
 ('differ in productivity, water-use efficiency, litter & root inputs (δ¹³C −26‰ vs −14‰)',0,{'lead':'C₃ vs C₄ plants '}),
 ('models apply the same SOC response regardless of photosynthetic pathway',0,{'lead':'Yet '}),
])
callout(s,0.6,6.05,6.0,0.95,'Does the C₃/C₄ nature of a transition set how much soil carbon is lost — and how fast it recovers?',accent=BLUE,fill='EAF4FB',tc='1B5E97')

# ============ 4. OBJECTIVES / APPROACH ============
s=content_slide(prs,4,TOTAL,'Approach','Objectives: from field data to a spatial model constraint')
add_image(s,0.55,1.75,12.3,3.5,f'{FG}/bg_framework.png',halign='center',valign='top')
add_rect(s,0.6,5.45,6.0,1.45,'EAF4FB',round=True)
add_rect(s,0.6,5.45,0.09,1.45,BLUE)
add_text(s,0.8,5.55,5.7,1.3,[
 {'runs':[{'t':'① MetaCRF','size':15,'bold':True,'color':BLUE}]},
 {'runs':[{'t':'Synthesise 1,802 field observations of SOC change across Brazil, resolved by C₃/C₄ transition → empirical carbon response functions.','size':12.5,'color':INK}],'space_before':3}],ls=1.03)
add_rect(s,6.9,5.45,6.0,1.45,'FFF6E9',round=True)
add_rect(s,6.9,5.45,0.09,1.45,ORANGE)
add_text(s,7.1,5.55,5.7,1.3,[
 {'runs':[{'t':'② SpatialTau','size':15,'bold':True,'color':'B5651D'}]},
 {'runs':[{'t':'Use those functions to constrain soil-carbon turnover time (τ) in the ORCHIDEE model, spatially → improved land-use CO₂ flux.','size':12.5,'color':INK}],'space_before':3}],ls=1.03)

# ============ 5. DATA ============
s=content_slide(prs,5,TOTAL,'Data','A Brazil-wide synthesis of soil-carbon change')
add_image(s,0.55,1.8,6.3,4.6,f'{FM}/image1.jpg',halign='center',valign='top')
body(s,7.0,1.85,5.9,3.9,[
 ('observations of SOC stock change (0–30 cm), reference vs converted system',0,{'lead':'1,802 '}),
 ('Cerrado, Atlantic Forest, Caatinga, Amazon fringe & southern temperate zones',0,{'lead':'Sites span '}),
 ('climate, soil, management & time since land-use change',0,{'lead':'Each paired with '}),
 ('transitions classified by photosynthetic pathway — four C₃↔C₄ types',0,{'lead':'Key step: '}),
])
chip(s,7.0,5.75,2.05,'1,802 obs',LBLUE,NAVY)
chip(s,9.2,5.75,2.05,'4 transitions',LBLUE,NAVY)
chip(s,11.4,5.75,1.45,'0–30 cm',LBLUE,NAVY)
callout(s,7.0,6.35,5.85,0.62,'National C₄:C₃ cropland ratio rose 31% → 37% (1950–2024).',accent=TEALG,fill='E9F8F2',tc='0B6B53',size=13)

# ============ 6. RESULT 1 ============
s=content_slide(prs,6,TOTAL,'Results · 1','C₄-directed transitions lose less soil carbon')
add_image(s,0.7,1.7,12.0,3.3,f'{FG}/fig2_transition.png',halign='center',valign='top')
body(s,0.6,5.08,8.1,1.9,[
 ('every transition caused net SOC loss (negative log response ratios)',0,{'lead':'Baseline: ','size':14.5}),
 ('from C₃, →C₄ lost far less than →C₃  (LRR −0.05 vs −0.14; P < 0.001)',0,{'lead':'Headline: ','mark':ORANGE,'size':14.5}),
 ('from C₄ systems the same direction holds (not significant)',0,{'lead':'Consistent: ','size':14.5}),
],ls=1.04)
callout(s,8.95,5.08,3.9,1.85,'Establishing C₄-dominated systems buffers soil-carbon loss.',accent=ORANGE,size=15)

# ============ 7. RESULT 2 ============
s=content_slide(prs,7,TOTAL,'Results · 2','Loss is sustained — its rate depends on the pathway')
add_image(s,0.7,1.7,12.0,3.3,f'{FM}/image3.jpg',halign='center',valign='top')
body(s,0.6,5.08,8.1,1.85,[
 ('SOC loss continues for decades after conversion',0,{'lead':'Persistent: ','size':14.5}),
 ('−0.15 %/yr converting to C₄ vs −0.18 %/yr to C₃',0,{'lead':'C₃ origin: ','leadcolor':C33,'size':14.5}),
 ('−0.02 %/yr converting to C₃ vs −0.16 %/yr to C₄',0,{'lead':'C₄ origin: ','leadcolor':C44,'size':14.5}),
],ls=1.04)
callout(s,8.95,5.08,3.9,1.85,'Both origin and destination pathway set the long-term loss rate.',accent=BLUE,fill='EAF4FB',tc='1B5E97',size=14.5)

# ============ 8. RESULT 3 ============
s=content_slide(prs,8,TOTAL,'Results · 3','C₄ targets buffer early loss; recovery timescales differ')
add_image(s,0.7,1.7,12.0,3.3,f'{FM}/image2.jpg',halign='center',valign='top')
body(s,0.6,5.08,8.1,1.85,[
 ('C₄-targeted transitions show smaller initial SOC loss',0,{'lead':'Early phase: ','size':14.5}),
 ('turning points ≈ 22 yr (C₃ origin), ≈ 17 yr (C₄ origin)',0,{'lead':'Attenuation: ','size':14.5}),
 ('different origin/target → different recovery timescale',0,{'lead':'Net effect: ','size':14.5}),
],ls=1.04)
callout(s,8.95,5.08,3.9,1.85,'The data define transition-specific response functions.',accent=TEALG,fill='E9F8F2',tc='0B6B53',size=14.5)

# ============ 9. SYNTHESIS ============
s=content_slide(prs,9,TOTAL,'Synthesis','Empirical C₃/C₄ carbon response functions')
add_image(s,0.55,1.8,7.4,4.9,f'{FG}/bg_crf.png',halign='center',valign='top')
body(s,8.1,2.1,4.8,3.6,[
 ('each transition → a characteristic loss magnitude + recovery timescale',0,{'lead':'From the data: '}),
 ('smaller early loss, faster return toward equilibrium',0,{'lead':'C₄-directed: ','leadcolor':C44}),
 ('curves fitted to annual SOC change (ln model) per transition type',0,{'lead':'Form: '}),
])
callout(s,8.1,5.85,4.75,1.05,'These curves are the empirical CRFs handed to the model.',accent=CYAN,fill='E7F6FB',tc='065A77',size=14.5)

# ============ 10. SPATIALTAU ============
s=content_slide(prs,10,TOTAL,'From data to model','Constraining soil-carbon turnover (τ) in ORCHIDEE')
add_image(s,0.55,1.75,12.3,3.55,f'{FG}/bg_spatialtau.png',halign='center',valign='top')
body(s,0.6,5.5,12.3,1.4,[
 ('τ = C_soil ⁄ input controls modelled SOC and its response to land-use change',0,{'lead':'Why τ: ','size':15}),
 ('adjust τ by transition type, apply spatially across Brazil, propagate to the land-use CO₂ flux',0,{'lead':'The constraint: ','size':15}),
],ls=1.03)

# ============ 11. IMPLICATIONS ============
s=content_slide(prs,11,TOTAL,'Implications','Why this matters for CLARiTy')
body(s,0.7,2.0,12.1,3.5,[
 ('integrating Earth-observation & field data into carbon-cycle models',0,{'lead':'Targets Challenge 3 — '}),
 ('a data-driven, C₃/C₄-resolved SOC response cuts a key source of land-use flux uncertainty',0,{'lead':'Reduces uncertainty: '}),
 ('C₄ cropland share is rising with CO₂ & management — the distinction matters more over time',0,{'lead':'Growing relevance: '}),
 ('meta-analysis → response functions → spatial model constraint, transferable beyond Brazil',0,{'lead':'A reusable workflow: '}),
],ls=1.25)
callout(s,0.7,5.95,12.2,0.95,'Goal: cut a leading source of land-use uncertainty in the global carbon budget.',accent=CYAN,fill='EAF4FB',tc=NAVY,size=16)

# ============ 12. CONCLUSIONS / NEXT ============
s=content_slide(prs,12,TOTAL,'Conclusions','Conclusions & next steps')
add_rect(s,0.6,1.9,6.0,4.9,'F4F8FB',round=True)
add_text(s,0.85,2.05,5.6,0.5,[{'runs':[{'t':'Conclusions','size':17,'bold':True,'color':NAVY}]}])
body(s,0.85,2.7,5.55,4.0,[
 ('all LUC reduces SOC, but C₄-directed transitions lose less and buffer early loss',0,{'size':15}),
 ('loss rate & recovery timescale depend on both origin and target pathway',0,{'size':15}),
 ('field data yield transition-specific carbon response functions',0,{'size':15}),
],ls=1.12)
add_rect(s,6.85,1.9,6.05,4.9,'FFF8F0',round=True)
add_text(s,7.1,2.05,5.6,0.5,[{'runs':[{'t':'Next steps','size':17,'bold':True,'color':'B5651D'}]}])
body(s,7.1,2.7,5.6,4.0,[
 ('finalise spatial τ maps & the ORCHIDEE constraint (SpatialTau)',0,{'size':15,'mark':ORANGE}),
 ('integrate with LUH2 / bookkeeping land-use forcing',0,{'size':15,'mark':ORANGE}),
 ('add remote-sensing constraints; extend beyond Brazil',0,{'size':15,'mark':ORANGE}),
],ls=1.12)

# ============ 13. THANKS ============
s=new_slide(prs)
add_rect(s,0,0,0.22,SH,NAVY)
add_rect(s,0,6.95,SW,0.55,NAVY)
add_image(s,0.6,0.7,2.7,1.15,CLARITY_LOGO,halign='left')
add_text(s,0.6,2.5,12.2,1.1,[{'runs':[{'t':'Thank you','size':44,'bold':True,'color':NAVY}]}])
add_rect(s,0.66,3.7,3.4,0.06,ORANGE)
add_text(s,0.6,4.0,12.2,1.0,[
 {'runs':[{'t':'Bo Yi','size':18,'bold':True,'color':NAVY},
          {'t':'   ·   LSCE / IPSL (CEA · CNRS · UVSQ)   ·   CLARiTy Challenge 3','size':15,'color':INK}]}])
add_text(s,0.6,4.75,12.2,1.4,[
 {'runs':[{'t':'Acknowledgements:  ','size':13,'bold':True,'color':NAVY},
          {'t':'P. Ciais and the LSCE / IPSL team, and CLARiTy partners (Exeter, LMU, UMD, IIASA, WUR, JRC, INPE).','size':13,'color':GREY}]},
 {'runs':[{'t':'Data:  ','size':13,'bold':True,'color':NAVY},
          {'t':'Brazil C₃/C₄ SOC meta-analysis (1,802 observations).','size':13,'color':GREY}],'space_before':4}])
add_text(s,0.62,6.97,8,0.5,[{'runs':[{'t':'Funded by Schmidt Sciences  ·  Virtual Institute for the Carbon Cycle (VICC)','size':12,'bold':True,'color':WHITE}]}],valign=MSO_ANCHOR.MIDDLE)
add_image(s,10.7,7.0,2.1,0.48,SCHMIDT_LOGO,halign='right')

# ---- speaker notes (≈12 min total) ----
NOTES=[
"[0:30] Good morning. I'm Bo Yi from LSCE. I'll show how a Brazil-wide meta-analysis of soil-carbon change can sharpen how our models represent land-use change — in two parts: an empirical synthesis (MetaCRF) and a spatial model constraint (SpatialTau).",
"[1:00] Land-use change is the most uncertain term in the global carbon budget — about ±0.7 GtC/yr across bookkeeping models, ~60% relative uncertainty. A big part of that lives in soil organic carbon, which models treat with simple, weakly-calibrated response functions. Tightening them is exactly what CLARiTy is about.",
"[1:00] Brazil is the world's most dynamic agricultural frontier. Expansion is dominated by soybean — a C3 crop — and sugarcane and tropical pastures, which are C4. C3 and C4 plants differ sharply in productivity and litter inputs — you can even see it in δ13C. Yet models ignore this. Our question: does the C3/C4 nature of a transition control how much soil carbon is lost, and how fast it recovers?",
"[1:00] Two objectives. First, MetaCRF: synthesise 1,802 field observations into C3/C4-specific carbon response functions. Second, SpatialTau: use those functions to constrain soil-carbon turnover time in ORCHIDEE, spatially, and propagate to the land-use flux.",
"[1:00] The dataset: 1,802 paired observations of topsoil carbon change across all of Brazil's biomes, each with climate, soil, management and time since conversion. Critically, every transition is classified by photosynthetic pathway. Note the C4:C3 cropland ratio has risen from 31 to 37% — C4 is growing.",
"[1:30] Result one. Every transition loses soil carbon — but the amount depends on the pathway. From C3 systems, converting to C4 loses far less than converting to another C3 system: log response ratio −0.05 versus −0.14, highly significant. The same direction holds from C4 systems. Establishing C4 systems buffers carbon loss.",
"[1:15] Result two: that loss is sustained for decades, but the rate depends on pathway. From C3, the annual loss is −0.15%/yr to C4 versus −0.18%/yr to C3. From C4, only −0.02%/yr to C3 versus −0.16%/yr to C4. Both the origin and the destination matter.",
"[1:15] Result three — the time dimension. C4-targeted transitions show smaller initial loss, and the trajectories attenuate, with turning points around 22 years for C3 origin and 17 for C4 origin. Different transitions have different recovery shapes — exactly what a response function should capture.",
"[1:00] Putting it together: each transition type collapses to a characteristic loss magnitude and recovery timescale — these ln-fits are the empirical carbon response functions. C4-directed transitions: smaller early loss, faster recovery.",
"[1:15] Now the modelling half. Turnover time tau — soil carbon over input — governs modelled SOC and its response to land use. We use the C3/C4 response functions to adjust tau by transition type, apply it spatially across Brazil in ORCHIDEE, and propagate to the land-use flux. The spatial tau maps are the work in progress in 04_SpatialTau.",
"[0:45] Why it matters for CLARiTy: this is squarely Challenge 3 — getting EO and field data into models. A data-driven, C3/C4-resolved soil response removes a real source of land-use flux uncertainty, and it matters more as C4 cropland grows. The workflow is reusable beyond Brazil.",
"[0:45] To conclude: all land-use change reduces soil carbon, but C4-directed transitions lose less and buffer early loss; rate and recovery depend on both origin and target. Next, we finalise the spatial tau constraint, integrate with the bookkeeping forcing, and add remote sensing.",
"[0:15] Thank you — happy to take questions. Thanks to Philippe Ciais and the LSCE team, the CLARiTy partners, and Schmidt Sciences / VICC for funding.",
]
for sl,nt in zip(prs.slides,NOTES):
    sl.notes_slide.notes_text_frame.text=nt

# ---- save + preview ----
out='Clarity Presentations_Bo Yi_V1(LSCE).pptx'
prs.save(out)
print('saved', out, os.path.getsize(out),'bytes; slides:',len(prs.slides.__iter__.__self__._sldIdLst))
paths=D.render_preview(D.SLIDE_OPS)
sheet=D.contact_sheet(paths)
print('preview:',sheet,'slides:',len(paths))
