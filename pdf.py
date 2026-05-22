from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle, HRFlowable,
    KeepTogether, PageBreak, Image as RLImage,
    BaseDocTemplate, PageTemplate, Frame, NextPageTemplate
)
import os
from PIL import Image as PILImage

OUTPUT = "Mahantesh_Interview_Project_Final.pdf"
UPLOADS = "assets"

# ── Palette ──────────────────────────────────────────────────────────────────
NAVY = colors.HexColor("#1B2A4A")
GOLD = colors.HexColor("#B8860B")
CREAM = colors.HexColor("#FAF8F3")
MID = colors.HexColor("#3D5A80")
LIGHT = colors.HexColor("#E8EDF4")
WHITE = colors.white
BLACK = colors.black

try:
  FONT_DIR = "fonts/dejavu-fonts-ttf-2.37/ttf"
  pdfmetrics.registerFont(TTFont("S",   f"{FONT_DIR}/DejaVuSerif.ttf"))
  pdfmetrics.registerFont(TTFont("SB",  f"{FONT_DIR}/DejaVuSerif-Bold.ttf"))
  pdfmetrics.registerFont(TTFont("SI",  f"{FONT_DIR}/DejaVuSerif-Italic.ttf"))
  pdfmetrics.registerFont(TTFont("SBI", f"{FONT_DIR}/DejaVuSerif-BoldItalic.ttf"))
  pdfmetrics.registerFontFamily("S", normal="S", bold="SB", italic="SI", boldItalic="SBI")
  SERIF = S = "S"
  SERIF_B = SB = "SB"
  SERIF_I = SI = "SI"
  SERIF_BI = SBI = "SBI"
except:
  SERIF = S = SERIF_B = SB = SERIF_I = SI = SERIF_BI = SBI = "Helvetica"

# ── Page geometry ─────────────────────────────────────────────────────────────
PAGE_W, PAGE_H = A4
LM = RM = 2.5*cm
TM = 2.8*cm
BM = 2.4*cm
BW = PAGE_W - LM - RM   # body width

# ── Font sizes ───────────────────────────────────────────────────────────────
FS = 10          # body
LEAD = 14          # leading
TAB = 0.45*inch   # indent tab

STUDENT_NAME = "Vidhatri H R"
REG_NO = "U16VH23A0097"
GUIDE = "Dr. Sushma Hugar"
PRINCIPAL = "Dr. Mahantesh N Aradhyamath"
COLLEGE = "Vijayanagar College, Hosapete"
UNIV = "Vijayanagara Sri Krishnadevaraya University, Ballari"
DEPT = "Faculty Department of English"
TITLE = "STAGE, SOCIETY, AND STRUGGLES: AN INTERVIEW WITH MAHANTESH MASARI NELLUKUDURE"
YEAR = "2025 – 26"
DATE = "23/05/2026"
PLACE = "Hosapete"

# ── Styles ────────────────────────────────────────────────────────────────────


def make_styles():
  s = {}
  s["body"] = ParagraphStyle("body", fontName=S, fontSize=FS, leading=LEAD,
                             alignment=TA_JUSTIFY, textColor=colors.HexColor("#222222"), spaceAfter=7)
  s["body_indent"] = ParagraphStyle("bi", parent=s["body"], leftIndent=TAB)
  s["h1"] = ParagraphStyle("h1", fontName=SB, fontSize=12, leading=16,
                           textColor=NAVY, spaceBefore=14, spaceAfter=3)
  s["h2"] = ParagraphStyle("h2", fontName=SB, fontSize=10.5, leading=14,
                           textColor=MID, spaceBefore=10, spaceAfter=3)
  s["q"] = ParagraphStyle("q", fontName=SB, fontSize=FS, leading=LEAD,
                          textColor=NAVY, spaceBefore=9, spaceAfter=2)
  s["a"] = ParagraphStyle("a", fontName=SI, fontSize=FS, leading=LEAD,
                          textColor=colors.HexColor("#222222"), leftIndent=TAB,
                          spaceBefore=0, spaceAfter=5, alignment=TA_JUSTIFY)
  s["caption"] = ParagraphStyle("cap", fontName=SI, fontSize=9, leading=13,
                                textColor=colors.HexColor("#666666"), alignment=TA_CENTER)
  s["img_cap"] = ParagraphStyle("icap", fontName=SI, fontSize=8.5, leading=12,
                                textColor=colors.HexColor("#555555"), alignment=TA_CENTER, spaceBefore=2, spaceAfter=5)
  s["kannada"] = ParagraphStyle("kan", fontName=SI, fontSize=11, leading=17,
                                textColor=NAVY, alignment=TA_CENTER, spaceBefore=3, spaceAfter=2)
  s["trans"] = ParagraphStyle("tr", fontName=SI, fontSize=FS, leading=LEAD,
                              textColor=colors.HexColor("#444444"), alignment=TA_CENTER, spaceBefore=2, spaceAfter=3)
  s["anhead"] = ParagraphStyle("anh", fontName=SB, fontSize=FS, leading=LEAD,
                               textColor=MID, spaceBefore=10, spaceAfter=2)
  # Formal page styles
  s["cover_inst"] = ParagraphStyle("ci", fontName=SB, fontSize=12, leading=17,
                                   alignment=TA_CENTER, textColor=BLACK, spaceAfter=3)
  s["cover_sub"] = ParagraphStyle("cs", fontName=S, fontSize=10.5, leading=15,
                                  alignment=TA_CENTER, textColor=BLACK, spaceAfter=3)
  s["cover_title"] = ParagraphStyle("ct", fontName=SB, fontSize=13, leading=18,
                                    alignment=TA_CENTER, textColor=BLACK, spaceAfter=5)
  s["cover_label"] = ParagraphStyle("cl", fontName=SB, fontSize=10.5, leading=14,
                                    alignment=TA_CENTER, textColor=BLACK)
  s["cover_value"] = ParagraphStyle("cv", fontName=S, fontSize=10.5, leading=14,
                                    alignment=TA_CENTER, textColor=BLACK)
  s["cert_body"] = ParagraphStyle("cb", fontName=S, fontSize=10.5, leading=16,
                                  alignment=TA_JUSTIFY, textColor=BLACK, spaceAfter=6)
  s["cert_bold"] = ParagraphStyle("cbold", fontName=SB, fontSize=10.5, leading=16,
                                  alignment=TA_JUSTIFY, textColor=BLACK)
  s["sig_name"] = ParagraphStyle("sn", fontName=SB, fontSize=10, leading=14,
                                 alignment=TA_CENTER, textColor=BLACK)
  s["sig_label"] = ParagraphStyle("sl", fontName=S, fontSize=9.5, leading=13,
                                  alignment=TA_CENTER, textColor=BLACK)
  s["idx_head"] = ParagraphStyle("ih", fontName=SB, fontSize=13, leading=18,
                                 alignment=TA_CENTER, textColor=BLACK, spaceAfter=12)
  s["label"] = ParagraphStyle("lbl", fontName=SB, fontSize=FS, leading=14, textColor=NAVY)
  s["value"] = ParagraphStyle("val", fontName=S, fontSize=FS, leading=14, textColor=BLACK)
  return s

# ── Chrome ────────────────────────────────────────────────────────────────────


def draw_chrome(canv, doc):
  w, h = A4
  canv.setStrokeColor(NAVY)
  canv.setLineWidth(2)
  canv.line(LM, h-TM+10, w-RM, h-TM+10)
  canv.setStrokeColor(GOLD)
  canv.setLineWidth(0.8)
  canv.line(LM, h-TM+7,  w-RM, h-TM+7)
  canv.setFont(SI, 8.5)
  canv.setFillColor(colors.HexColor("#555555"))
  canv.drawString(LM, h-TM+14, "BA Degree Project | Department of English")
  canv.drawRightString(w-RM, h-TM+14, "Stage, Society, and Struggles — An Interview")
  canv.setStrokeColor(NAVY)
  canv.setLineWidth(1.5)
  canv.line(LM, BM-8, w-RM, BM-8)
  canv.setFont(SI, 8.5)
  canv.setFillColor(colors.HexColor("#555555"))
  canv.drawString(LM, BM-18, STUDENT_NAME)
  canv.drawCentredString(w/2, BM-18, f"— {doc.page} —")


def no_chrome(canv, doc): pass

# ── Helpers ───────────────────────────────────────────────────────────────────


def fit_image(path, max_w, max_h):
  im = PILImage.open(path)
  iw, ih = im.size
  ratio = iw/ih
  if max_w/ratio <= max_h:
    return RLImage(path, width=max_w, height=max_w/ratio)
  return RLImage(path, width=max_h*ratio, height=max_h)


def logo_img(path, max_w, max_h):
  """Like fit_image but preserves PNG alpha transparency."""
  im = PILImage.open(path)
  iw, ih = im.size
  ratio = iw / ih
  if max_w / ratio <= max_h:
    w, h = max_w, max_w / ratio
  else:
    w, h = max_h * ratio, max_h
  mask = "auto" if im.mode == "RGBA" else None
  return RLImage(path, width=w, height=h, mask=mask)


def cimg(path, max_w, max_h, ST, cap):
  img = fit_image(path, max_w, max_h)
  tbl = Table([[img]], colWidths=[BW],
              style=[("ALIGN", (0, 0), (-1, -1), "CENTER"),
                     ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)])
  return [tbl, Paragraph(cap, ST["img_cap"])]


def sec(text, ST, level=1):
  key = "h1" if level == 1 else "h2"
  out = [Paragraph(text, ST[key])]
  if level == 1:
    out.append(HRFlowable(width=BW, thickness=1.5, color=NAVY, spaceAfter=5))
  else:
    out.append(HRFlowable(width=BW*0.38, thickness=0.8, color=GOLD, spaceAfter=4))
  return out


def qa(num, q, a, ST):
  return KeepTogether([Paragraph(f"{num}. {q}", ST["q"]), Paragraph(a, ST["a"])])


def img_cell(path, mw, mh):
  return fit_image(path, mw, mh)


def thin_hr(color=colors.HexColor("#CCCCCC")):
  return HRFlowable(width=BW, thickness=0.5, color=color, spaceAfter=0)

# ════════════════════════════════════════════════════════════════════════════
# FORMAL PAGES
# ════════════════════════════════════════════════════════════════════════════


def page_title_cover(story, ST):
  """Page 1 — Title / Cover page"""

  # Logos: University left, College right
  LOGO_H = 72
  u_logo = logo_img(f"{UPLOADS}/University.jpg", LOGO_H, LOGO_H)
  c_logo = logo_img(f"{UPLOADS}/College.png",    LOGO_H, LOGO_H)
  logo_tbl = Table([[u_logo, c_logo]], colWidths=[BW/2, BW/2])
  logo_tbl.setStyle(TableStyle([
      ("ALIGN",          (0, 0), (0, 0), "LEFT"),
      ("ALIGN",          (1, 0), (1, 0), "RIGHT"),
      ("VALIGN",         (0, 0), (-1, -1), "MIDDLE"),
      ("LEFTPADDING",    (0, 0), (-1, -1), 0),
      ("RIGHTPADDING",   (0, 0), (-1, -1), 0),
      ("TOPPADDING",     (0, 0), (-1, -1), 0),
      ("BOTTOMPADDING",  (0, 0), (-1, -1), 0),
  ]))
  story.append(logo_tbl)
  story.append(Spacer(1, 10))

  # Institution name
  story.append(Paragraph("BELLARI V.V SANGHA'S", ST["cover_inst"]))
  story.append(Paragraph("VIJAYANAGAR COLLEGE HOSAPETE", ST["cover_inst"]))
  story.append(Paragraph(
      "(Affiliated to Vijayanagara Sri Krishnadevaraya University Ballari.)",
      ST["cover_sub"]))
  story.append(Spacer(1, 14))
  story.append(HRFlowable(width=BW, thickness=1, color=BLACK, spaceAfter=12))

  story.append(Paragraph("Bachelor of Arts", ST["cover_sub"]))
  story.append(Paragraph("Faculty Department of English", ST["cover_sub"]))
  story.append(Spacer(1, 10))
  story.append(Paragraph("A project report on", ST["cover_sub"]))
  story.append(Spacer(1, 10))
  story.append(Paragraph(TITLE, ST["cover_title"]))
  story.append(Spacer(1, 12))

  # Submitted in partial fulfilment
  sub_s = ParagraphStyle("sub_s", fontName=S, fontSize=10, leading=15,
                         alignment=TA_CENTER, textColor=BLACK)
  story.append(Paragraph(
      "SUBMITTED IN PARTIAL FULFILMENT OF THE REQUIREMENTS<br/>"
      "FOR THE AWARD OF DEGREE IN", sub_s))
  story.append(Spacer(1, 6))
  story.append(Paragraph("<b>Bachelor Of Arts</b>", ST["cover_sub"]))
  story.append(Spacer(1, 18))

  # Submitted by table
  story.append(Paragraph("<b>Submitted by</b>", ST["cover_sub"]))
  story.append(Spacer(1, 6))
  sub_tbl = Table(
      [[Paragraph("<b>NAME</b>", ST["cover_label"]), Paragraph("<b>REG.NO</b>", ST["cover_label"])],
       [Paragraph(f"<b>{STUDENT_NAME}</b>", ST["cover_label"]), Paragraph(f"<b>{REG_NO}</b>", ST["cover_label"])]],
      colWidths=[BW*0.5, BW*0.5])
  sub_tbl.setStyle(TableStyle([
      ("BOX", (0, 0), (-1, -1), 1, BLACK),
      ("INNERGRID", (0, 0), (-1, -1), 0.5, BLACK),
      ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
      ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
      ("ALIGN", (0, 0), (-1, -1), "CENTER"),
  ]))
  story.append(sub_tbl)
  story.append(Spacer(1, 20))

  story.append(Paragraph("<b>Under the Guidance of</b>", ST["cover_sub"]))
  story.append(Spacer(1, 4))
  story.append(Paragraph(f"<b>{GUIDE}</b>", ST["cover_inst"]))
  story.append(Spacer(1, 4))
  story.append(Paragraph(
      f"FACULTY DEPARTMENT OF ENGLISH {COLLEGE.upper()},", ST["cover_sub"]))
  story.append(Spacer(1, 12))
  story.append(HRFlowable(width=BW, thickness=1, color=BLACK, spaceAfter=10))
  story.append(Paragraph(f"ACADEMIC YEAR <b>{YEAR}</b>.", ST["cover_sub"]))
  story.append(PageBreak())


def page_certificate(story, ST):
  """Page 2 — Certificate"""
  story.append(Spacer(1, 0.3*inch))
  story.append(Paragraph("VIJAYANAGAR COLLEGE, HOSAPETE", ST["cover_inst"]))
  story.append(Spacer(1, 8))
  # College logo centred
  c_logo = logo_img(f"{UPLOADS}/College.png", 55, 55)
  story.append(Table([[c_logo]], colWidths=[BW], style=[
      ("ALIGN", (0, 0), (-1, -1), "CENTER"),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
  ]))
  story.append(Spacer(1, 8))
  story.append(HRFlowable(width=BW*0.6, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=4))
  story.append(Paragraph("<u><b>CERTIFICATE</b></u>", ST["cover_inst"]))
  story.append(HRFlowable(width=BW*0.6, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=18))

  cert_text = (
      f"This is to certify that the project report titled <b>{TITLE}</b> "
      f"is being submitted here for the award of the <b>DEGREE OF BACHELOR OF ARTS</b> "
      f"awarded by <b>VIJAYANAGARA SRI KRISHNADEVARAYA UNIVERSITY, BALLARI</b> for the "
      f"academic year <b>2025-2026</b>. The result of the original research work completed and submitted by."
  )
  story.append(Paragraph(cert_text, ST["cert_body"]))
  story.append(Spacer(1, 10))

  name_tbl = Table(
      [[Paragraph(f"<b>{STUDENT_NAME}</b>", ST["cert_bold"]),
        Paragraph(f"<b>REG.NO: {REG_NO}</b>", ST["cert_bold"])]],
      colWidths=[BW*0.5, BW*0.5])
  name_tbl.setStyle(TableStyle([
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
      ("ALIGN", (1, 0), (1, 0), "RIGHT"),
  ]))
  story.append(name_tbl)
  story.append(Spacer(1, 10))
  story.append(Paragraph(
      "Under our guidance and supervision, the report embodies the result of this "
      "investigation and visit to the various department concerned.", ST["cert_body"]))
  story.append(Spacer(1, 30))

  # Signature table — Guide (left) | HOD (right)
  sig_line = HRFlowable(width=BW*0.35, thickness=0.8, color=BLACK, spaceAfter=4)
  guide_col = [
      Spacer(1, 28),
      HRFlowable(width=BW*0.35, thickness=0.8, color=BLACK, spaceAfter=4),
      Paragraph("Signature of the Project Guide", ST["sig_label"]),
      Paragraph(f"<b>{GUIDE}</b>", ST["sig_name"]),
  ]
  hod_col = [
      Spacer(1, 28),
      HRFlowable(width=BW*0.35, thickness=0.8, color=BLACK, spaceAfter=4),
      Paragraph("Signature of the HOD", ST["sig_label"]),
      Paragraph(f"<b>{GUIDE}</b>", ST["sig_name"]),
      Paragraph("<b>HEAD</b>", ST["sig_name"]),
      Paragraph("Department of English", ST["sig_label"]),
      Paragraph("Vijayanagar College,", ST["sig_label"]),
      Paragraph("Hosapete — 583 201.", ST["sig_label"]),
  ]
  sig_tbl = Table([[guide_col, hod_col]], colWidths=[BW*0.5, BW*0.5])
  sig_tbl.setStyle(TableStyle([
      ("VALIGN", (0, 0), (-1, -1), "TOP"),
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
  ]))
  story.append(sig_tbl)
  story.append(Spacer(1, 24))

  # Principal signature centred
  story.append(Spacer(1, 20))
  prin_col = [
      HRFlowable(width=BW*0.35, thickness=0.8, color=BLACK, spaceAfter=4),
      Paragraph("Signature of the Principal", ST["sig_label"]),
      Paragraph(f"<b>{PRINCIPAL}</b>", ST["sig_name"]),
      Paragraph("Principal", ST["sig_label"]),
      Paragraph("Vijayanagar College", ST["sig_label"]),
      Paragraph("HOSAPETE", ST["sig_label"]),
  ]
  prin_tbl = Table([[prin_col]], colWidths=[BW])
  prin_tbl.setStyle(TableStyle([
      ("ALIGN", (0, 0), (-1, -1), "CENTER"),
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
  ]))
  story.append(prin_tbl)
  story.append(Spacer(1, 20))

  pl_date = Table(
      [[Paragraph(f"<b>Place:</b> {PLACE}", ST["cert_body"]),
        Paragraph(f"<b>Date:</b> {DATE}", ST["cert_body"])]],
      colWidths=[BW*0.5, BW*0.5])
  pl_date.setStyle(TableStyle([
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
      ("ALIGN", (1, 0), (1, 0), "RIGHT"),
  ]))
  story.append(pl_date)
  story.append(PageBreak())


def page_declaration(story, ST):
  """Page 3 — Declaration"""
  story.append(Spacer(1, 0.3*inch))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=4))
  story.append(Paragraph("<u><b>DECLARATION</b></u>", ST["cover_inst"]))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=18))

  story.append(Paragraph(
      f"I hereby declare that this project report entitled <b>{TITLE}</b> is the work carried out by us "
      f"in the Department of English, <b>VIJAYANAGAR COLLEGE HOSAPETE</b>, under the guidance of "
      f"<b>{GUIDE}</b>, Faculty Department of English, <b>VIJAYANAGAR COLLEGE HOSAPETE</b>.",
      ST["cert_body"]))
  story.append(Paragraph(
      f"I am submitting this project for the partial fulfilment of the requirement for the award of a "
      f"<b>BACHELOR OF ARTS</b> degree by the <b>Vijayanagara Sri Krishnadevaraya University, Ballari</b> "
      f"during the period <b>2025-2026</b>.",
      ST["cert_body"]))
  story.append(Spacer(1, 20))

  decl_tbl = Table(
      [[Paragraph("<b>Project Fellow:</b>", ST["cert_bold"]),
        Paragraph("<b>Reg No.</b>", ST["cert_bold"]),
        Paragraph("<b>Signature</b>", ST["cert_bold"])],
       [Paragraph(f"<b>{STUDENT_NAME}</b>", ST["cert_body"]),
        Paragraph(f"<b>{REG_NO}</b>", ST["cert_body"]),
        Paragraph("", ST["cert_body"])]],
      colWidths=[BW*0.35, BW*0.35, BW*0.3])
  decl_tbl.setStyle(TableStyle([
      ("BOX", (0, 0), (-1, -1), 0.8, BLACK),
      ("INNERGRID", (0, 0), (-1, -1), 0.5, BLACK),
      ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
      ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
      ("ROWBACKGROUNDS", (0, 0), (-1, -1), [LIGHT, WHITE]),
  ]))
  story.append(decl_tbl)
  story.append(Spacer(1, 24))

  pl_date = Table(
      [[Paragraph(f"<b>Place:</b> {PLACE}", ST["cert_body"]),
        Paragraph(f"<b>Date:</b> {DATE}", ST["cert_body"])]],
      colWidths=[BW*0.5, BW*0.5])
  pl_date.setStyle(TableStyle([
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
      ("ALIGN", (1, 0), (1, 0), "RIGHT"),
  ]))
  story.append(pl_date)
  story.append(PageBreak())


def page_guide_cert(story, ST):
  """Page 4 — Guide Certificate"""
  story.append(Spacer(1, 0.3*inch))
  story.append(Paragraph("BALLARI V.V SANGHA'S", ST["cover_inst"]))
  story.append(Paragraph("VIJAYANAGAR COLLEGE HOSAPETE", ST["cover_inst"]))
  story.append(Paragraph(
      "(Affiliated to Vijayanagara Sri Krishnadevaraya University Ballari.)",
      ST["cover_sub"]))
  story.append(Spacer(1, 6))
  # College logo centred
  c_logo = logo_img(f"{UPLOADS}/College.png", 55, 55)
  story.append(Table([[c_logo]], colWidths=[BW], style=[
      ("ALIGN", (0, 0), (-1, -1), "CENTER"),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
  ]))
  story.append(Spacer(1, 6))
  story.append(Paragraph("<b>Department of English</b>", ST["cover_sub"]))
  story.append(Spacer(1, 10))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=4))
  story.append(Paragraph("<u><b>Guide Certificate</b></u>", ST["cover_inst"]))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=18))

  story.append(Paragraph(
      f"This is to certify that the project work entitled <b>{TITLE}</b> is a work carried out by "
      f"<b>{STUDENT_NAME}</b> REG NO. <b>{REG_NO}</b> submitted in partial fulfilment of the "
      f"requirement for the award of <b>BACHELOR OF ARTS OF VIJAYANAGARA SRI KRISHNADEVARAYA "
      f"UNIVERSITY BALLARI</b>. Through UG B.A., degree "
      f"\"<b>VIJAYANAGARA COLLEGE HOSAPETE</b>\", is an authentic work carried out under my guidance. "
      f"The matter embodied in this project work has not been submitted earlier for the award of any "
      f"degree or diploma to the best of my knowledge and belief.",
      ST["cert_body"]))
  story.append(Spacer(1, 36))

  story.append(HRFlowable(width=BW*0.35, thickness=0.8, color=BLACK, spaceAfter=4))
  story.append(Paragraph(f"<b>{GUIDE}</b>", ST["sig_name"]))
  story.append(Paragraph("Project Guide", ST["sig_label"]))
  story.append(PageBreak())


def page_index(story, ST):
  """Page 5 — Index"""
  story.append(Spacer(1, 0.4*inch))
  story.append(Paragraph("<u><b>INDEX</b></u>", ST["idx_head"]))
  story.append(Spacer(1, 10))

  idx_data = [
      [Paragraph("<b>Sl. No.</b>", ST["cover_label"]),
       Paragraph("<b>Content</b>", ST["cover_label"]),
       Paragraph("<b>Page No.</b>", ST["cover_label"])],
      [Paragraph("1", ST["cover_value"]), Paragraph("Introduction",
                                                    ST["cover_value"]),  Paragraph("6", ST["cover_value"])],
      [Paragraph("2", ST["cover_value"]), Paragraph("Background of the Artist",
                                                    ST["cover_value"]), Paragraph("7", ST["cover_value"])],
      [Paragraph("3", ST["cover_value"]), Paragraph("Photo Gallery",
                                                    ST["cover_value"]), Paragraph("9", ST["cover_value"])],
      [Paragraph("4", ST["cover_value"]), Paragraph("Questionnaire",
                                                    ST["cover_value"]), Paragraph("10", ST["cover_value"])],
      [Paragraph("5", ST["cover_value"]), Paragraph("Report of the Interview",
                                                    ST["cover_value"]), Paragraph("15", ST["cover_value"])],
      [Paragraph("6", ST["cover_value"]), Paragraph("Acknowledgement",
                                                    ST["cover_value"]), Paragraph("18", ST["cover_value"])],
  ]
  idx_tbl = Table(idx_data, colWidths=[BW*0.15, BW*0.65, BW*0.2])
  idx_tbl.setStyle(TableStyle([
      ("BOX",          (0, 0), (-1, -1), 1, BLACK),
      ("INNERGRID",    (0, 0), (-1, -1), 0.5, BLACK),
      ("BACKGROUND",   (0, 0), (-1, 0), LIGHT),
      ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, CREAM]),
      ("TOPPADDING",   (0, 0), (-1, -1), 7),
      ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
      ("LEFTPADDING",  (0, 0), (-1, -1), 10),
      ("RIGHTPADDING", (0, 0), (-1, -1), 10),
      ("ALIGN",        (0, 0), (0, -1), "CENTER"),
      ("ALIGN",        (2, 0), (2, -1), "CENTER"),
  ]))
  story.append(idx_tbl)
  story.append(NextPageTemplate("main"))
  story.append(PageBreak())


# ════════════════════════════════════════════════════════════════════════════
# MAIN CONTENT
# ════════════════════════════════════════════════════════════════════════════

def collage_page(story, ST):
  story += sec("Photo Gallery", ST, 1)
  story.append(Paragraph(
      "A glimpse into the world of Mahantesh Masari Nellukudure — on stage, "
      "in character, and during the interview.", ST["caption"]))
  story.append(Spacer(1, 8))

  GAP = 8
  HALF = (BW - GAP) / 2

  # Row 1: stage_3 (Nataka) | stage_4 (env awareness)
  r1 = Table([[img_cell(f"{UPLOADS}/artist_on_stage_3.jpg", HALF, 140),
               img_cell(f"{UPLOADS}/artist_on_stage_4.jpg", HALF, 140)]],
             colWidths=[HALF, HALF])
  r1.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
  c1 = Table([[Paragraph("Scene from a Janapada Nataka performance", ST["img_cap"]),
               Paragraph("Bayalata for environmental &amp; social awareness", ST["img_cap"])]],
             colWidths=[HALF, HALF])
  c1.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))

  # Row 2: stage_1 (full troupe, wide) | stage_2 (red light, portrait)
  W1 = BW*0.58
  W2 = BW*0.42 - GAP
  r2 = Table([[img_cell(f"{UPLOADS}/artist_on_stage_1.jpg", W1, 130),
               img_cell(f"{UPLOADS}/artist_on_stage_2.jpg", W2, 130)]],
             colWidths=[W1, W2])
  r2.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
  c2 = Table([[Paragraph("Performing with the full troupe", ST["img_cap"]),
               Paragraph("Dramatic moment under stage lights", ST["img_cap"])]],
             colWidths=[W1, W2])
  c2.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))

  # Row 3: character costume | standing with Vidhatri
  r3 = Table([[img_cell(f"{UPLOADS}/artist_dressed_as_character.jpg", HALF, 150),
               img_cell(f"{UPLOADS}/interview_Vidhatri_and_artist_standing_looking_at_camera.jpg", HALF, 150)]],
             colWidths=[HALF, HALF])
  r3.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
  c3 = Table([[Paragraph("Mahantesh in full character costume", ST["img_cap"]),
               Paragraph("Interviewer Vidhatri H R with Mahantesh at his residence", ST["img_cap"])]],
             colWidths=[HALF, HALF])
  c3.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, -1), GAP),
                          ("RIGHTPADDING", (1, 0), (1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))

  for el in [r1, c1, Spacer(1, 7), r2, c2, Spacer(1, 7), r3, c3]:
    story.append(el)
  story.append(PageBreak())


def build_main_content(story, ST):
  # ── Interview details box ────────────────────────────────────────────────
  story += sec("Introduction", ST, 1)

  det_data = [
      [Paragraph("<b>Interviewer</b>", ST["label"]),       Paragraph("Vidhatri H R", ST["value"])],
      [Paragraph("<b>Artist Interviewed</b>", ST["label"]),
       Paragraph("Mahantesh Masari Nellukudure", ST["value"])],
      [Paragraph("<b>Art Form</b>", ST["label"]),
       Paragraph("Janapada Nataka (Folk Theatre) and Bayalata", ST["value"])],
      [Paragraph("<b>Date of Interview</b>", ST["label"]), Paragraph("17th May 2026", ST["value"])],
      [Paragraph("<b>Location</b>", ST["label"]),
       Paragraph("The Artist's Residence, Mariyammanahalli", ST["value"])],
  ]
  det_tbl = Table(det_data, colWidths=[BW*0.33, BW*0.67])
  det_tbl.setStyle(TableStyle([
      ("ROWBACKGROUNDS", (0, 0), (-1, -1), [CREAM, WHITE]),
      ("BACKGROUND", (0, 0), (0, -1), LIGHT),
      ("BOX", (0, 0), (-1, -1), 1, NAVY),
      ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
      ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
      ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
      ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
  ]))
  story.append(det_tbl)
  story.append(Spacer(1, 10))

  # ── Meaning and significance ─────────────────────────────────────────────
  story += sec("The Meaning and Significance of an Interview", ST, 2)
  story.append(Paragraph(
      "An interview is not just a simple question-and-answer session; for an artist, it is a powerful "
      "platform for personal expression. While an artist usually communicates through their performance, "
      "costumes, and dialogues on stage, an interview gives them a direct voice as a human being. It "
      "allows them to share their unseen struggles, their creative inspirations, and the deep philosophy "
      "behind their craft. For traditional folk artists, who often dedicate their entire lives to their "
      "art without mainstream media recognition, being interviewed is a moment of profound validation. "
      "It provides them with a sense of pride, making them realise that their life's dedication is seen, "
      "respected, and deeply valued by society.", ST["body"]))
  story.append(Paragraph(
      "Interviews play a crucial role in popularising unrecognised artists. Many exceptionally talented "
      "folk performers remain confined strictly to their local villages, their true identities hidden "
      "behind the characters they play. An interview brings them out of the shadows and into the "
      "spotlight. It transforms them from local village performers into celebrated cultural guardians. "
      "By sharing their unique stories, an interview spreads their name to a much wider audience, "
      "potentially opening doors to new opportunities and support. Ultimately, it immortalises the "
      "artist's legacy, ensuring that their lifelong contributions to art and society are permanently "
      "recorded for future generations.", ST["body"]))

  # ── What is Bayalata ─────────────────────────────────────────────────────
  story += sec("What is Bayalata?", ST, 2)
  story.append(Paragraph(
      "Bayalata is a traditional form of open-air folk theatre predominantly popular in the rural "
      "regions of Karnataka. The word itself literally translates to \"open-field play,\" where "
      "<i>Bayalu</i> means open space and <i>Aata</i> means play or performance. Historically "
      "performed late at night during village festivals or post-harvest seasons, a Bayalata performance "
      "combines vibrant costumes, energetic dances, live folk music, and powerful dialogues. While "
      "traditional acts often depicted rich stories from Indian epics and mythology, artists today "
      "frequently use this powerful medium to address contemporary social issues. Bayalata is not just "
      "a source of entertainment; it is a communal celebration that binds villages together while "
      "keeping local morals, traditions, and the richness of the Kannada language alive.", ST["body"]))

  # ── Why an interview ─────────────────────────────────────────────────────
  story += sec("The Choice of Project: Why an Interview?", ST, 2)
  story.append(Paragraph(
      "For this project, a personal interview was chosen to allow interaction with new people and to "
      "learn from their unique life experiences. Furthermore, as a student of classical music, the "
      "interviewer has a deep, natural appreciation for all art forms, which naturally drew them toward "
      "exploring the world of traditional folk art. On a personal level, taking up this interview was "
      "a deliberate step to improve communication skills and build the courage to speak confidently "
      "with new people.", ST["body"]))
  story.append(Paragraph(
      "Beyond personal growth, there was a stronger social intention for this project. The goal was to "
      "shine a light on unrecognised artists. The project aimed to give an artist the platform to feel "
      "seen, ensuring they experience a sense of satisfaction and pride in knowing that their life's "
      "work is valued and respected by the younger generation. Interacting with such an artist turned "
      "out to be a profoundly beautiful and enriching experience.", ST["body"]))

  # ── Why Mahantesh ────────────────────────────────────────────────────────
  story += sec("The Subject: Why Mahantesh Masari Nellukudure?", ST, 2)
  story.append(Paragraph(
      "Mahantesh Masari Nellukudure was specifically chosen for this interview because his journey is "
      "incredibly inspiring. He is a first-generation practitioner of Bayalata in his family, meaning "
      "he built his artistic legacy from the ground up. He is a remarkably wise, humble man who "
      "remains deeply grounded in his roots.", ST["body"]))
  story.append(Paragraph(
      "There are many traditional artists around who possess immense talent, yet their identities often "
      "remain stagnant, confined strictly to their local regions. These unsung heroes deserve far more "
      "encouragement, support, and widespread recognition for keeping cultural heritage alive. "
      "Mahantesh is a perfect example of such a dedicated but regionally confined talent, making him "
      "the ideal subject for this project.", ST["body"]))

  # ── Purpose & objectives ─────────────────────────────────────────────────
  story += sec("Purpose and Objectives of the Project", ST, 2)
  story.append(Paragraph(
      "Through this report, the primary objective is to bring out a deeper version of Mahantesh's "
      "personality — a side of him that rarely gets the chance to be expressed off the stage. While "
      "audiences know him for his brilliant performances, this interview unfolds his life in three "
      "different lenses:", ST["body"]))

  obj_data = [
      [Paragraph("1.", ST["body"]), Paragraph(
          "As a person, exploring his everyday struggles and his resilience.", ST["body"])],
      [Paragraph("2.", ST["body"]), Paragraph(
          "The artist's profound love for his mother tongue, Kannada.", ST["body"])],
      [Paragraph("3.", ST["body"]), Paragraph(
          "The artist's visionary thoughts for society and his relentless dedication to using folk art as a medium to eradicate social evils.", ST["body"])],
  ]
  obj_tbl = Table(obj_data, colWidths=[BW*0.05, BW*0.95])
  obj_tbl.setStyle(TableStyle([
      ("LEFTPADDING", (0, 0), (0, -1), 4), ("LEFTPADDING", (1, 0), (1, -1), 4),
      ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
      ("VALIGN", (0, 0), (-1, -1), "TOP"),
  ]))
  story.append(obj_tbl)
  story.append(Spacer(1, 4))

  story.append(Paragraph(
      "Through this interview, the main objective is to bring out the real person behind the stage "
      "makeup. The project aims to deeply understand how art has shaped his life from childhood to "
      "where he is today. He has faced many hardships, right from his parents not supporting him to "
      "facing insults because of his village accent and lack of formal education. This report seeks to "
      "extract how he came out of these struggles and how art gave him the strength to face the world.",
      ST["body"]))
  story.append(Paragraph(
      "Another striking element is his work in social awareness. The goal is to connect the dots "
      "between the artist who performs on stage and the human being who cares so much about society. "
      "It explores how his plays about stopping child marriage and promoting cleanliness actually "
      "reflect his true personality and his pain. Overall, the central idea behind this interview is "
      "to bring out his hidden wisdom, his deep love for the Kannada language, and his unbelievable "
      "dedication to traditional art, no matter how hard life gets.", ST["body"]))

  # ── Background ───────────────────────────────────────────────────────────
  story.append(KeepTogether(
      sec("Background of the Artist", ST, 1) + [Paragraph(
          "Mahantesh Masari Nellukudure is a humble, traditional drama artist who comes from a small, "
          "lower-class farming family in Nellukudure, Vijayanagara district, Karnataka. He started "
          "performing at the very young age of six through various school activities. Continuing his "
          "passion for art was not easy, as his parents restricted him from going out and wanted him to "
          "focus solely on his studies. However, his strong attraction to theatre drew him to "
          "Mariyammanahalli, leaving his loved ones behind.", ST["body"])]
  ))
  story.append(Paragraph(
      "Under the guardianship of Mata Manjamma Jogati, he found a safe haven. Although he got several "
      "opportunities to learn and perform, he initially struggled to get lead roles due to his lack of "
      "formal education and literacy. Nevertheless, the people he met over time and the experience he "
      "gained from every show became the treasure he carries with him today.", ST["body"]))
  story.append(Paragraph(
      "His inspirations have been many. He draws motivation from every artist he works with and admires, "
      "especially his gurus Paguli Pampajja, Padmashri Manjamma Jogati, and Dr. Basavaraj. From 2011 to "
      "2014, he participated in around 25 plays. In 2016, he got his first main character role in a drama "
      "by Chandrashekar Vastrad called \"Matanada Kallu,\" organised by \"Ranga Samskruti Kala Tanda.\"", ST["body"]))
  story.append(Paragraph(
      "His journey has not been without hardships. To survive, he took up odd jobs — selling flowers in "
      "the market, working at a textile shop, and doing whatever work came his way. Yet he never left his "
      "art. His dedication was recognised when he was awarded the \"Sadhaka Ratna Kala Raja Prashasthi\" "
      "by Supreme Court Judge Santosh Hegde in 2023. He was also honoured with the \"Best Actor\" award "
      "by the Sanjeevini Kala Trust, and Zee Kannada awarded him \"Best Worker.\"", ST["body"]))
  story.append(Paragraph(
      "In 2018, he took a significant step by founding his own organisation, \"Rangaloka Grameena "
      "Abhivrudhi Samsthe Reg Nellukudure.\" Today, he leads a team of 60 artists, providing them with "
      "employment and performing opportunities. Beyond the stage, he actively uses Bayalata and street "
      "plays to raise awareness on social issues such as child marriage, sanitation, and education — "
      "making his art a tool for community good.", ST["body"]))

  story.append(PageBreak())

  # ── COLLAGE ──────────────────────────────────────────────────────────────
  collage_page(story, ST)

  # ── QUESTIONNAIRE ─────────────────────────────────────────────────────────
  story += sec("Questionnaire", ST, 1)

  # Listening photo at top of questionnaire
  story += cimg(f"{UPLOADS}/interview_Vidhatri_listening_while_artist_answering.jpg",
                BW*0.72, 130, ST, "Vidhatri H R listening as the artist shares his experiences")
  story.append(Spacer(1, 8))

  qas = [
      (1,  "Sir, please tell us about your family and your hometown.",
           "My name is Mahantesh Masari Nellukudure. I come from a small, lower-class farmer's family "
           "in Masari Nellukudure, Vijayanagara district, Karnataka. My father's name is Daderappa "
           "and my mother's name is Huligemma."),
      (2,  "Who is your inspiration?",
           "I have many inspirations. I take inspiration from every artist I work with and every artist "
           "I admire, especially my gurus Paguli Pampajja, Padmashri Manjamma Jogati, and Dr. Basavaraj."),
      (3,  "What made you choose this field?",
           "At the very young age of six, I used to actively participate in various co-curricular "
           "activities in school. I used to sing and dance whenever I was given an opportunity. I never "
           "waited for a big stage. My deep interest in this field made me choose this path."),
      (4,  "What were your struggles in the initial times when you had just started?",
           "Since my parents weren't supportive enough, I had to leave my house. I came to "
           "Mariyammanahalli, and here I was privileged to meet so many great artists. People like "
           "Basavaraj helped me get chances in various shows. From 2011 to 2014, I participated in "
           "around 25 plays. In 2016, I got the main character in a drama by Chandrashekar Vastrad "
           "called \"Matanada Kallu.\" The organisation called \"Ranga Samskruti Kala Tanda\" provided "
           "me with many opportunities."),
      (5,  "How do people treat you when you are off the stage?",
           "Many times, people are respectful. However, sometimes people behave carelessly once the "
           "work is done and do not even care about the artist. On the other hand, there are also some "
           "people who are genuinely friendly and supportive of us."),
      (6,  "Please remember one proud moment you felt at any time in your life.",
           "When I was awarded the \"Sadhaka Ratna Kala Raja Prashasthi,\" I received it from Santosh "
           "Hegde Sir, a Supreme Court judge. I took my parents there, and it was a very proud moment "
           "for them. Seeing their sense of satisfaction and pride in me is the proudest moment I have "
           "ever felt."),
      (7,  "What work done by you gives you a sense of satisfaction at the end of the day?",
           "For me, when I finish my act and people come to me smiling to say, \"It was a wonderful "
           "show,\" it gives me a lot of happiness. How much money I earn doesn't really matter at the "
           "end of the day."),
      (8,  "Is drama or music only for the sake of entertainment?",
           "Along with entertaining the public, these art forms infuse good morals into people. It is "
           "also a way of expressing human emotions. Traditional arts are part of our customs and our "
           "identity as Indians. We must embrace and respect them."),
      (9,  "Nowadays people consume a huge amount of entertainment through digital media; is it "
           "essential to digitalise every piece of art?",
           "The mode of communication has changed from oral to digital. There is no harm in recording "
           "and uploading every act, provided it reaches the right viewers. It also helps to preserve "
           "the art form for the future."),
      (10, "In this fast-moving lifestyle, do you think it has impacted the interest towards these art forms?",
           "Yes, it is true that people are not as patient as before. The older generation was far more "
           "curious and excited about these traditional plays. However, it also depends a lot on the "
           "artist and how they hold the viewers' attention through their acting. It is a very important "
           "responsibility of an artist to attract the crowd and keep them hooked."),
      (11, "How long do you perform in one go?",
           "Our shows range from one hour to even three days long."),
      (12, "How can youth make the best use of technology for embracing art? Since technology has "
           "hugely impacted today's youth, what are its disadvantages?",
           "Technology today is as harmful as it is useful. In my opinion, the youth are wasting a lot "
           "of time in useless doomscrolling. People should use the internet to learn new skills and "
           "embrace them. It provides many opportunities by making artists and their work easily reachable."),
      (13, "Does art have the power to bring good social changes? Do you feel drama can be used for "
           "societal awareness?",
           "My aim is to protect traditional art and, through it, educate people about societal issues "
           "like \"Beti Bachao, Beti Padhao,\" \"Swachh Bharat,\" toilet construction, and premature "
           "marriages. My vision is to eradicate bad practices in society. We do this by organising "
           "\"Bayalata\" and \"Bidi Nataka\" (street plays) using a village accent so locals can easily relate."),
      (14, "Do you have experiences where you have noticed changes in people's practices after such impactful acts?",
           "Sometimes, when the play is done, the people who are victims of these social disasters — "
           "like girls facing child marriage — come to us. They share that they have been suffering "
           "from the exact problems we depicted through our story."),
      (15, "What is lacking in today's youth as an audience compared to older generations?",
           "According to me, today's youth are losing their ethics. The younger generation does not "
           "value morals as much. Through my art, I try to depict the struggles of a mother bringing "
           "up her children, the hardships of a farmer yielding good crops, the patience of Mother "
           "Earth, and more."),
      (16, "How can we preserve local languages since people have reduced the usage of their mother tongue?",
           "A language dies only when people stop using it. It is everyone's responsibility to preserve "
           "it by speaking it regularly. Do not pollute Kannada by mixing words from other languages "
           "while talking; use pure Kannada, love the language, and embrace its richness. I never use "
           "other languages, even when I chat on social media. I have around 6,000 contacts, and every "
           "chat is strictly in Kannada. In fact, I don't know any language other than Kannada."),
      (17, "What do you feel could happen to this art form five years from now?",
           "As long as I am alive, I will preserve this art and help it grow by teaching the next "
           "generation. Five years from now, the culture will be well-preserved, and we will make sure "
           "new artists come up."),
      (18, "Do you like to modify or mix different forms of art (like pop or film music) for creativity, "
           "or do you prefer authentic traditional art?",
           "Sometimes, mixing two different genres is a good idea, as long as it doesn't destroy the "
           "core ethics of the art form. But carrying it out the traditional way is more important and "
           "helps preserve its true nature. I have observed a few youths nowadays infusing words that "
           "might not be appealing, though it feels like entertainment to them. It is not good at all. "
           "I have even warned and requested them not to write such songs or scripts."),
      (19, "What can we do to preserve the art not just as an artist, but as a responsible citizen?",
           "One should respect the art forms, culture, and traditions of their native land. It is very "
           "important for everyone to be proud of who they are and stay grounded in their roots. We "
           "should never think that our culture is not good enough while praising Western culture. We "
           "must embrace and encourage the people who are dedicating their lives to these arts."),
      (20, "When did you enter this field? What is your formal education?",
           "I entered the field in 2011. Paguli Pampajja, who was honoured with the Rajyotsava "
           "Prashasti and has done thousands of acts, gave me my start. In 2011, for the drama "
           "\"Sangya Balya\" written by Dr. Chandrashekar Kambar, Pampajja offered me the opportunity "
           "to play a female role. This was my first ever time on stage. From 2011 to 2014, I became "
           "famous for female roles alone. People didn't even recognise that I was male until I removed "
           "my makeup. I took part in over 25 shows during those years."),
      (21, "Was it hard to work with people who had formally learnt the art? What are the challenges "
           "you faced while learning to act?",
           "Yes, it is indeed very hard to match the skills of a formally trained artist. My formal "
           "education is only up to the 7th standard, yet I have worked with people who have completed "
           "their MA in performing arts and even PhD holders. I struggled with my village accent of "
           "Kannada, and a few times I was pushed aside because I had trouble learning dialogues the "
           "right way. However, the directors trusted me. They saw my devotion to the craft and gave "
           "me opportunities every time."),
      (22, "According to you, what is the most essential thing to keep in mind while acting?",
           "The most essential thing while acting is to bring the emotion out from within us. For "
           "example, if there is a scene where a mother has passed away and you are in great grief, "
           "you should actually get tears in your eyes. Truly feeling and expressing the emotion of "
           "losing a mother is both the most challenging and the most essential thing an artist practises."),
      (23, "You also teach acting to the young generation; how do they perceive you?",
           "Wherever my students see me outside — even in the market — they just run to me and "
           "introduce me to their parents. Their eyes sparkle when they see me. They admire me a lot, "
           "and I feel so proud of them."),
      (24, "Have you ever experienced insults while you are outside for a show?",
           "Yes, insults happen, and sometimes we have even cried. But the strong determination to "
           "never leave this field is always there. That keeps us strong through any trouble."),
      (25, "Have you ever performed on TV shows? Do you want to work in the TV or film industry if ever given a chance?",
           "Yes, I have been invited to TV shows for small roles in serials and talent shows. A few "
           "times, I had to skip them due to personal family problems. One time, I actually went for a "
           "TV show, but due to some political reasons, I was not given a character in the act. Instead, "
           "I worked as a light boy. Zee Kannada channel even awarded me the \"Best Worker\" award for "
           "that! I would surely want to work in TV shows if I am ever given the opportunity again."),
      (26, "Are there any awards that you have been honoured with?",
           "In 2023, I was awarded the \"Sadhaka Ratna Kala Raja Prashasthi,\" which I received from "
           "Supreme Court Judge Santosh Hegde. I was also awarded \"Best Actor\" by the Sanjeevini "
           "Kala Trust, and Zee Kannada awarded me \"Best Worker.\""),
      (27, "What are your hobbies? What do you do in your free time apart from practising for the stage?",
           "In my free time, I study music and learn new songs. I also sell flowers in the market, "
           "work at a textile shop, or do odd jobs at other shops to earn a penny. Whenever I have no "
           "bookings for programmes, I do any random work to survive, but I will never leave my art."),
      (28, "Sir, you have your own organisation. Please shed some light on it.",
           "In 2018, I inaugurated my own organisation, \"Rangaloka Grameena Abhivrudhi Samsthe Reg "
           "Nellukudure.\" I invited great people to the launch, like Belagal Veeranna (a puppet show "
           "performer), Saalumarada Thimmakka, Manjamma Jogati, Nagaratnamma (who acted with "
           "Dr. Rajkumar), Hagadi Pampajja, and Andoni Veeramma. At present, I lead a whole team of "
           "60 artists to whom I provide employment and opportunities."),
  ]
  for num, q, a in qas:
    story.append(qa(num, q, a, ST))

  story.append(PageBreak())

  # ── REPORT OF THE INTERVIEW ───────────────────────────────────────────────
  story += sec("Report of the Interview", ST, 1)
  story.append(Paragraph(
      "The primary intention of conducting this interview was to uncover the artist's wisdom regarding "
      "three main topics: his efforts to eradicate social disasters, his devotion to the Kannada "
      "language, and his concerns regarding growing technology. Upon reviewing the conversation, it can "
      "be confidently stated that clear, insightful, and highly satisfactory answers were received for "
      "all the questions asked. His responses provided a deep understanding of his values and his mission as an artist.",
      ST["body"]))

  for heading, body_text in [
      ("1.  Vision to Eradicate Social Evils",
       "Clear answers were received regarding how art can bring social change. He is a visionary "
       "man who believes theatre is not just for entertainment, but a tool for education. He actively "
       "uses his street plays (Bayalata and Bidi Nataka) to speak against societal evils like "
       "premature marriages and poor sanitation, while promoting causes like \"Beti Bachao, Beti "
       "Padhao\" and \"Swachh Bharat.\" The most impactful proof of his success is that victims of "
       "these social disasters, such as young girls facing child marriage, have approached him after "
       "his shows to share their personal struggles. This shows that his art truly connects with "
       "people and makes them reflect on real-life issues."),
      ("2.  Deep Love and Respect for Kannada",
       "The questions regarding his connection to his mother tongue were answered with pure "
       "authenticity. He holds a profound love for the Kannada language. Early in his career, he "
       "struggled to correct his village accent and adapt to formal stage speech. Despite facing "
       "insults, he remained keen to learn and improve. Today, his dedication is so strong that he "
       "refuses to mix words from other languages into his speech. Even on social media, "
       "communicating with over 6,000 contacts, he types exclusively in Kannada. Furthermore, "
       "despite not completing his formal education, his deep connection to the language makes him "
       "capable of writing meaningful poetry and thoughtful dialogues."),
      ("3.  Perspectives on Growing Technology",
       "When asked about the modern digital era, his answers were incredibly balanced and insightful. "
       "He correctly identified that modern technology is as harmful as it is useful. He expressed "
       "genuine concern that today's youth waste a lot of time on useless doomscrolling and are "
       "losing their patience and moral ethics. However, he does not hate technology. Instead, he "
       "believes the youth should use the internet to learn new art forms and embrace their culture. "
       "He acknowledges that digital media is a powerful tool to preserve traditional art and make "
       "artists easily reachable to a wider audience."),
  ]:
    hp = Paragraph(heading, ST["anhead"])
    bp = Paragraph(body_text, ST["body_indent"])
    box = Table([[hp], [bp]], colWidths=[BW-20])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CREAM),
        ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
        ("LINEBEFORE", (0, 0), (0, -1), 4, GOLD),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(KeepTogether([box, Spacer(1, 7)]))

  story.append(Paragraph(
      "As this report concludes, it successfully brings out the core elements intended from his life "
      "story. The responses gathered were completely satisfactory. Every answer came straight "
      "from his heart, matching exactly with what the interview aimed to extract.", ST["body"]))
  story.append(Paragraph(
      "Looking back at his answers, they provide a clear direction about who he is as a person. It "
      "becomes evident that art did not just give him a profession; it actually shaped his entire "
      "character. Through his hardships, like running away from home and doing odd jobs like selling "
      "flowers just to survive, art taught him patience and resilience. It kept him moving forward.",
      ST["body"]))
  story.append(Paragraph(
      "His answers also proved how his social awareness acts are deeply connected to his personality. "
      "He is a very selfless man. He uses his own struggles to educate others so that society can "
      "become a better place. Even though he only studied until the 7th standard, his life experiences "
      "and his devotion have made him a very wise and pure-hearted person. In the end, this interview "
      "proves that Mahantesh Sir is not just performing a role on stage; he is genuinely living a life "
      "dedicated to doing good for people and protecting his roots.", ST["body"]))
  story.append(Paragraph(
      "Mahantesh Masari Nellukudure's journey is truly inspiring. At present, he leads a team of 60 "
      "artists through his organisation, Rangaloka Grameena Abhivrudhi Samsthe, providing them with "
      "employment and opportunities. Going from a small kid who chased his interest in drama to "
      "establishing an organisation and managing the expenses of an entire team is a huge milestone.",
      ST["body"]))
  story.append(Paragraph(
      "He is not driven by money; instead, a simple sense of satisfaction and the audience's respect "
      "keep him moving forward. He continues to preserve this traditional art despite all the struggles "
      "and setbacks he has faced.", ST["body"]))

  story.append(Spacer(1, 8))
  story.append(Paragraph(
      "To beautifully summarise his grounded nature and his connection to his roots, here is a "
      "traditional folk song he sang during the interview:", ST["body"]))

  # Singing photo
  story += cimg(f"{UPLOADS}/interview_artist_singing_with_his_guru.jpg",
                BW*0.82, 110, ST,
                "Mahantesh singing the folk song with his guru during the interview")
  story.append(Spacer(1, 6))

  # Folk song box — transliterated
  song_content = []
  for line in ["Belagaagi naaneddu yaar yaara neneyali,",
               "Yellu jeerige beleyola.",
               "Yellu jeerige beleyola bhumitaayina,",
               "Eddondu galige nenedena."]:
    song_content.append(Paragraph(f"<i>{line}</i>", ST["kannada"]))
  song_content.append(Spacer(1, 6))
  song_content.append(HRFlowable(width=BW*0.45, thickness=0.5, color=GOLD, hAlign="CENTER"))
  song_content.append(Spacer(1, 5))
  for line in ["When I wake up in the morning, whom all do I remember?",
               "The one who grows sesame and cumin.",
               "I recall her, who is Mother Earth,",
               "and the moment I wake up, I devote my time to her."]:
    song_content.append(Paragraph(line, ST["trans"]))

  song_tbl = Table([[song_content]], colWidths=[BW-20])
  song_tbl.setStyle(TableStyle([
      ("BACKGROUND", (0, 0), (-1, -1), CREAM),
      ("BOX", (0, 0), (-1, -1), 1.2, NAVY),
      ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
      ("LEFTPADDING", (0, 0), (-1, -1), 14), ("RIGHTPADDING", (0, 0), (-1, -1), 14),
  ]))
  story.append(song_tbl)
  story.append(Spacer(1, 16))
  story.append(HRFlowable(width=BW, thickness=1.5, color=NAVY))
  story.append(Spacer(1, 4))
  story.append(Paragraph("— End of Report —", ST["caption"]))
  story.append(NextPageTemplate("nochr"))
  story.append(PageBreak())

def page_citations(story, ST):
  """Citations page"""
  story.append(Spacer(1, 0.3*inch))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=4))
  story.append(Paragraph("<u><b>CITATIONS</b></u>", ST["cover_inst"]))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=18))

  url_style = ParagraphStyle("url", fontName=SI, fontSize=9, leading=13,
                             textColor=colors.HexColor("#1A5276"), spaceAfter=10, leftIndent=14)

  citations = [
      ("1.",
       "Bayalata: An Overview",
       "Dr. Jyoti Annarao",
       "https://www.ijfmr.com/papers/2025/3/48175.pdf"),
      ("2.",
       "Bayalaata — Wikipedia",
       None,
       "https://en.wikipedia.org/wiki/Bayalaata"),
      ("3.",
       "Preparing for an Interview",
       "Goucher College — Career Education Office",
       "https://www.goucher.edu/career-education-office/documents/Preparing-for-an-Interview.pdf"),
      ("4.",
       "Interview Video — Stage, Society, and Struggles",
       "YouTube — complete recording of the interview conducted for this project",
       "https://www.youtube.com/watch?v=f5Nyefh-dHY"),
      ("5.",
       "Karnataka Janapada Vishwavidyalaya — Study and Preservation of Karnataka Folklore",
       "Government of Karnataka, Haveri",
       "https://haveri.nic.in/en/public-utility/karnataka-janapada-vishwavidyalaya/"),
      ("6.",
       "Janapada Loka — Museum Promoting Native Folk Art Forms",
       None,
       "https://janapadaloka.in/"),
      ("7.",
       "Historical Studies on Traditional Open-Air Theatres",
       "Digital Library of India",
       "https://archive.org/details/dli.ministry.12036"),
      ("8.",
       "Folk Arts of Karnataka — Wikipedia",
       "Encyclopedia of Karnataka's Traditional Folk Arts",
       "https://en.wikipedia.org/wiki/Folk_arts_of_Karnataka"),
  ]

  for num, title, source, url in citations:
    label = f"<b>{num}  {title}</b>"
    if source:
      label += f"  —  {source}"
    story.append(Paragraph(label, ST["cert_body"]))
    story.append(Paragraph(url, url_style))


def page_acknowledgement(story, ST):
  """Last page — Acknowledgement"""
  story.append(Spacer(1, 0.3*inch))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=4))
  story.append(Paragraph("<u><b>ACKNOWLEDGEMENT</b></u>", ST["cover_inst"]))
  story.append(HRFlowable(width=BW*0.5, thickness=1.5, color=BLACK, hAlign="CENTER", spaceAfter=18))

  story.append(Paragraph(
      "The satisfaction and excitement that accompany the successful completion of any task would be "
      "incomplete without the mention of several individuals whose professional guidance and "
      "encouragement helped me in the successful completion of this project work.", ST["cert_body"]))
  story.append(Paragraph(
      f"I sincerely thank our research guide and mentor <b>{GUIDE}</b>, <b>Faculty Department of English</b>, "
      f"for her constant guidance, inspiration, and wholehearted co-operation during the completion "
      f"of the project.", ST["cert_body"]))
  story.append(Paragraph(
      f"I take the opportunity to thank <b>{PRINCIPAL}</b>, Principal of <b>VIJAYANAGAR COLLEGE "
      f"HOSAPETE</b>. I also take the opportunity to thank the Head of the Department <b>{GUIDE}</b>, "
      f"<b>Department of English</b>, who provided us with the academic environment for the success of our project.",
      ST["cert_body"]))
  story.append(Paragraph(
      "I sincerely thank all teaching faculties of English for their support, inspiration, and "
      "wholehearted co-operation during the completion of the project.", ST["cert_body"]))
  story.append(Paragraph(
      "I take this opportunity to thank the Almighty God, our beloved Parents, our Seniors and our "
      "Friends who have been a constant blessing and aspiration.", ST["cert_body"]))
  story.append(Spacer(1, 24))

  story.append(Paragraph("Project Fellow:", ST["cert_body"]))
  story.append(Spacer(1, 4))
  story.append(Paragraph(f"<b>{STUDENT_NAME}</b>", ST["cert_bold"]))
  story.append(Paragraph(f"Reg No. <b>{REG_NO}</b>", ST["cert_body"]))
  story.append(Spacer(1, 16))

  pl_date = Table(
      [[Paragraph(f"<b>Place:</b> {PLACE}", ST["cert_body"]),
        Paragraph(f"<b>Date:</b> {DATE}", ST["cert_body"])]],
      colWidths=[BW*0.5, BW*0.5])
  pl_date.setStyle(TableStyle([
      ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
      ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
      ("ALIGN", (1, 0), (1, 0), "RIGHT"),
  ]))
  story.append(pl_date)


# ════════════════════════════════════════════════════════════════════════════
# ASSEMBLE & BUILD
# ════════════════════════════════════════════════════════════════════════════
def main():
  if os.path.dirname(OUTPUT):
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
  ST = make_styles()
  story = []

  # ── Formal pages (no header/footer) ──────────────────────────────────────
  page_title_cover(story, ST)
  page_certificate(story, ST)
  page_declaration(story, ST)
  page_guide_cert(story, ST)
  page_index(story, ST)

  # ── Main content ──────────────────────────────────────────────────────────
  build_main_content(story, ST)

  # ── Citations (no chrome) ───────────────────────────────────────────
  page_citations(story, ST)
  story.append(PageBreak())

  # ── Acknowledgement (no chrome) ───────────────────────────────────────────
  page_acknowledgement(story, ST)

  # ── Build doc ─────────────────────────────────────────────────────────────
  frame = Frame(LM, BM, BW, PAGE_H-TM-BM,
                leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
  doc = BaseDocTemplate(OUTPUT, pagesize=A4,
                        leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                        title=TITLE, author=STUDENT_NAME)
  doc.addPageTemplates([
      PageTemplate(id="cover", frames=[frame], onPage=no_chrome),
      PageTemplate(id="main",  frames=[frame], onPage=draw_chrome),
      PageTemplate(id="nochr", frames=[frame], onPage=no_chrome),
  ])
  doc.build(story)
  print("Done -> " + OUTPUT)


if __name__ == "__main__":
  main()
