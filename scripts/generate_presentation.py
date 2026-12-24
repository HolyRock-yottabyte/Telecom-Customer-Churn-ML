"""
Programatik olarak Notebook deney çıktılarından (results/evaluation_metrics.json)
ve yüksek çözünürlüklü grafiklerden (figures/) 12 slaytlık, konuşmacı notlu,
16:9 akademik PowerPoint sunumu (.pptx) üretir.
"""
import json
from pathlib import Path
from PIL import Image as PILImage

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_JSON = PROJECT_DIR / "results" / "evaluation_metrics.json"
FIGURES_DIR = PROJECT_DIR / "figures"
PPTX_OUTPUT = PROJECT_DIR / "mehmet_mert_kutlukaya_besir_adil_araboga_sunum.pptx"

STUDENT_NAMES = "Mehmet Mert Kutlukaya ve Beşir Adil Araboğa"
FONT_MAIN = "Calibri"

# Tutarlı akademik renk paleti (Notebook ve PDF ile birebir uyumlu)
C_NAVY = RGBColor(0x1B, 0x36, 0x5D)
C_NAVY_DARK = RGBColor(0x11, 0x24, 0x40)
C_PETROL = RGBColor(0x00, 0x6D, 0x77)
C_ORANGE = RGBColor(0xE0, 0x7A, 0x5F)
C_TEXT = RGBColor(0x1E, 0x29, 0x3B)
C_MUTED = RGBColor(0x47, 0x55, 0x69)
C_BG = RGBColor(0xF8, 0xFA, 0xFC)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_CARD = RGBColor(0xF1, 0xF5, 0xF9)
C_ACCENT_BG = RGBColor(0xEB, 0xF4, 0xF6)
C_ORANGE_BG = RGBColor(0xFD, 0xF2, 0xEE)
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def fmt_tr(val: float, decimals: int = 4) -> str:
    return f"{val:.{decimals}f}".replace(".", ",")


def fmt_int_tr(val: int) -> str:
    return f"{int(val):,}".replace(",", ".")


def set_slide_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_notes(slide, text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text.strip()


def add_header_footer(slide, title: str, section_tag: str, page_num: int, total_pages: int = 12):
    """Tüm içerik slaytları için standart üst başlık şeridi ve alt bilgi ekler."""
    set_slide_bg(slide, C_WHITE)

    # Üst ince vurgu şeridi
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.10))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = C_NAVY
    top_bar.line.fill.background()

    # Bölüm etiketi (küçük petrol mavisi etiket)
    tag_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.20), Inches(8.0), Inches(0.28))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
    p_tag = tf_tag.paragraphs[0]
    r_tag = p_tag.add_run()
    r_tag.text = section_tag.upper()
    r_tag.font.name = FONT_MAIN
    r_tag.font.size = Pt(10)
    r_tag.font.bold = True
    r_tag.font.color.rgb = C_PETROL

    # Ana slayt başlığı
    title_box = slide.shapes.add_textbox(Inches(0.55), Inches(0.44), Inches(12.2), Inches(0.52))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    r_t = p_t.add_run()
    r_t.text = title
    r_t.font.name = FONT_MAIN
    r_t.font.size = Pt(22)
    r_t.font.bold = True
    r_t.font.color.rgb = C_NAVY

    # Başlık altı ince çizgi
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.00), Inches(12.23), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = C_BORDER
    line.line.fill.background()

    # Alt bilgi çizgisi
    f_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.03), Inches(12.23), Inches(0.015))
    f_line.fill.solid()
    f_line.fill.fore_color.rgb = C_BORDER
    f_line.line.fill.background()

    # Alt bilgi metni (sol)
    f_left = slide.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(9.5), Inches(0.30))
    tf_fl = f_left.text_frame
    tf_fl.margin_left = tf_fl.margin_top = tf_fl.margin_right = tf_fl.margin_bottom = 0
    p_fl = tf_fl.paragraphs[0]
    r_fl = p_fl.add_run()
    r_fl.text = f"Python ile Makine Öğrenmesi — Proje 1: Telekom Müşteri Kaybı Tahmini  |  {STUDENT_NAMES}"
    r_fl.font.name = FONT_MAIN
    r_fl.font.size = Pt(9.5)
    r_fl.font.color.rgb = C_MUTED

    # Slayt numarası (sağ)
    f_right = slide.shapes.add_textbox(Inches(11.3), Inches(7.08), Inches(1.48), Inches(0.30))
    tf_fr = f_right.text_frame
    tf_fr.margin_left = tf_fr.margin_top = tf_fr.margin_right = tf_fr.margin_bottom = 0
    p_fr = tf_fr.paragraphs[0]
    p_fr.alignment = PP_ALIGN.RIGHT
    r_fr = p_fr.add_run()
    r_fr.text = f"{page_num} / {total_pages}"
    r_fr.font.name = FONT_MAIN
    r_fr.font.size = Pt(9.5)
    r_fr.font.bold = True
    r_fr.font.color.rgb = C_NAVY


def add_card(slide, left, top, width, height, fill_color=C_CARD, border_color=C_BORDER, accent_left_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(0.75)

    if accent_left_color is not None:
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + Inches(0.08), Inches(0.08), height - Inches(0.16))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent_left_color
        bar.line.fill.background()
    return shape


def add_kpi_card(slide, left, top, width, height, value_text: str, label_text: str, accent_color=C_NAVY, bg_color=C_ACCENT_BG):
    add_card(slide, left, top, width, height, fill_color=bg_color, border_color=C_BORDER, accent_left_color=accent_color)
    tb = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.10), width - Inches(0.24), height - Inches(0.16))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = value_text
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(22)
    r1.font.bold = True
    r1.font.color.rgb = accent_color

    p2 = tf.add_paragraph()
    p2.space_before = Pt(2)
    r2 = p2.add_run()
    r2.text = label_text
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = C_TEXT


def add_bullets(slide, left, top, width, height, title: str, items, title_color=C_NAVY, font_size=13, space_after=6):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    first = True
    if title:
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(6)
        r0 = p0.add_run()
        r0.text = title
        r0.font.name = FONT_MAIN
        r0.font.size = Pt(font_size + 2)
        r0.font.bold = True
        r0.font.color.rgb = title_color
        first = False

    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            lead, rest = item
            r_b = p.add_run()
            r_b.text = "• " + lead + " "
            r_b.font.name = FONT_MAIN
            r_b.font.size = Pt(font_size)
            r_b.font.bold = True
            r_b.font.color.rgb = C_TEXT

            r_t = p.add_run()
            r_t.text = rest
            r_t.font.name = FONT_MAIN
            r_t.font.size = Pt(font_size)
            r_t.font.color.rgb = C_TEXT
        else:
            r = p.add_run()
            r.text = "• " + item
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            r.font.color.rgb = C_TEXT


def add_picture_fitted(slide, img_path: Path, box_left, box_top, box_width, box_height):
    """Görseli en-boy oranını koruyarak hedef kutunun merkezine yerleştirir."""
    with PILImage.open(img_path) as im:
        w_px, h_px = im.size
    box_w = float(box_width)
    box_h = float(box_height)
    scale = min(box_w / w_px, box_h / h_px)
    final_w = int(w_px * scale)
    final_h = int(h_px * scale)
    final_l = int(float(box_left) + (box_w - final_w) / 2)
    final_t = int(float(box_top) + (box_h - final_h) / 2)
    return slide.shapes.add_picture(str(img_path), final_l, final_t, width=final_w, height=final_h)


def style_table(table, col_widths, header_bg=C_NAVY, font_size=10.5, highlight_row_idx=None):
    for i, w in enumerate(col_widths):
        table.columns[i].width = w

    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)

            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = header_bg
            elif highlight_row_idx is not None and r_idx == highlight_row_idx:
                cell.fill.fore_color.rgb = C_ACCENT_BG
            elif r_idx % 2 == 0:
                cell.fill.fore_color.rgb = C_BG
            else:
                cell.fill.fore_color.rgb = C_WHITE

            for p in cell.text_frame.paragraphs:
                p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
                for run in p.runs:
                    run.font.name = FONT_MAIN
                    run.font.size = Pt(font_size)
                    if r_idx == 0:
                        run.font.bold = True
                        run.font.color.rgb = C_WHITE
                    elif highlight_row_idx is not None and r_idx == highlight_row_idx:
                        run.font.bold = True
                        run.font.color.rgb = C_NAVY
                    else:
                        run.font.color.rgb = C_TEXT


def generate_presentation():
    if not RESULTS_JSON.exists():
        raise FileNotFoundError(f"Deney sonuçları bulunamadı: {RESULTS_JSON}")

    with open(RESULTS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    ds = data["dataset"]
    rates = data["eda_train_rates"]
    num_eda = data["eda_train_numeric"]
    comp = {r["Model"]: r for r in data["model_comparison"]}
    rf = comp["Random Forest"]
    lr = comp["Logistic Regression"]
    gb = comp["Gradient Boosting"]
    rf_cm = data["confusion_matrices"]["Random Forest"]
    thr_info = data["threshold_optimization"]
    thr_def = thr_info["test_comparison"][0]
    thr_opt = thr_info["test_comparison"][1]
    top_shap = data["xai_top_original_shap"]
    top_perm = data["xai_top_permutation_f1"]
    cost_scenarios = data["cost_sensitive_scenarios"]
    cases = data["individual_cases"]

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    # ==========================================================================
    # SLAYT 1: KAPAK SLAYDI
    # ==========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1, C_NAVY)

    # Sol dekoratif turuncu-petrol şerit
    stripe1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), SLIDE_H)
    stripe1.fill.solid()
    stripe1.fill.fore_color.rgb = C_ORANGE
    stripe1.line.fill.background()

    stripe2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.28), Inches(0), Inches(0.10), SLIDE_H)
    stripe2.fill.solid()
    stripe2.fill.fore_color.rgb = C_PETROL
    stripe2.line.fill.background()

    # Üst ders etiketi
    tb_course = s1.shapes.add_textbox(Inches(0.95), Inches(0.85), Inches(11.5), Inches(0.45))
    tf = tb_course.text_frame
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = "PYTHON İLE MAKİNE ÖĞRENMESİ  •  DÖNEM SONU BİTİRME PROJESİ (PROJE 1)"
    r.font.name = FONT_MAIN
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = C_ORANGE

    # Ana Başlık
    tb_title = s1.shapes.add_textbox(Inches(0.95), Inches(1.45), Inches(11.6), Inches(2.1))
    tf = tb_title.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = "Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini ve Açıklanabilir Risk Analizi"
    r.font.name = FONT_MAIN
    r.font.size = Pt(31)
    r.font.bold = True
    r.font.color.rgb = C_WHITE

    # İngilizce Alt Başlık
    tb_sub = s1.shapes.add_textbox(Inches(0.95), Inches(3.60), Inches(11.4), Inches(0.75))
    tf = tb_sub.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = "Customer Churn Prediction and Explainable Risk Analysis in the Telecommunications Sector Using Machine Learning Methods"
    r.font.name = FONT_MAIN
    r.font.size = Pt(15)
    r.font.italic = True
    r.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    # Ayırıcı çizgi
    div = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(4.52), Inches(11.4), Inches(0.025))
    div.fill.solid()
    div.fill.fore_color.rgb = C_PETROL
    div.line.fill.background()

    # Öğrenciler bilgisi
    tb_auth = s1.shapes.add_textbox(Inches(0.95), Inches(4.78), Inches(11.4), Inches(0.90))
    tf = tb_auth.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = "Hazırlayanlar:  "
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(15)
    r1.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    r2 = p1.add_run()
    r2.text = STUDENT_NAMES
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(17)
    r2.font.bold = True
    r2.font.color.rgb = C_WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(6)
    r3 = p2.add_run()
    r3.text = "Öğrenme Türü: Gözetimli İkili Sınıflandırma  |  Veri Seti: IBM Telco Customer Churn  |  Dil: Python"
    r3.font.name = FONT_MAIN
    r3.font.size = Pt(12)
    r3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    # Alt özet rozetleri (3 adet)
    badges = [
        (f"{fmt_int_tr(ds['rows'])} Müşteri × {ds['columns']} Sütun", f"Genel Kayıp Oranı: %{fmt_tr(ds['churn_rate_pct'], 2)}"),
        ("5 Sınıflandırıcı + XAI / SHAP", "Veri Sızıntısız Pipeline & 5-Katlı CV"),
        (f"Nihai Model: Random Forest", f"Test F1: {fmt_tr(rf['Test F1'])}  |  ROC-AUC: {fmt_tr(rf['Test ROC-AUC'])}"),
    ]
    for i, (b_top, b_bot) in enumerate(badges):
        bx = Inches(0.95 + i * 3.88)
        card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, bx, Inches(5.95), Inches(3.62), Inches(0.95))
        card.adjustments[0] = 0.08
        card.fill.solid()
        card.fill.fore_color.rgb = C_NAVY_DARK
        card.line.color.rgb = C_PETROL
        card.line.width = Pt(1.0)
        tb = s1.shapes.add_textbox(bx + Inches(0.18), Inches(6.05), Inches(3.30), Inches(0.75))
        tf_b = tb.text_frame
        tf_b.word_wrap = True
        pb1 = tf_b.paragraphs[0]
        rb1 = pb1.add_run()
        rb1.text = b_top
        rb1.font.name = FONT_MAIN
        rb1.font.size = Pt(13)
        rb1.font.bold = True
        rb1.font.color.rgb = C_ORANGE if i == 2 else C_WHITE
        pb2 = tf_b.add_paragraph()
        pb2.space_before = Pt(3)
        rb2 = pb2.add_run()
        rb2.text = b_bot
        rb2.font.name = FONT_MAIN
        rb2.font.size = Pt(10.5)
        rb2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    add_notes(
        s1,
        "Merhaba hocam ve arkadaşlar. Ben Mehmet Mert Kutlukaya / Beşir Adil Araboğa. "
        "Bugün 'Python ile Makine Öğrenmesi' dersi kapsamında hazırladığımız telekomünikasyon sektöründe "
        "müşteri kaybı (churn) tahmini ve açıklanabilir risk analizi projemizi sunacağız."
    )

    # ==========================================================================
    # SLAYT 2: PROBLEM TANIMI VE ARAŞTIRMA SORULARI
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header_footer(s2, "Problem Tanımı ve Araştırma Soruları", "1. Giriş ve Kapsam", 2)

    # Sol kart: Problem Tanımı
    add_card(s2, Inches(0.55), Inches(1.25), Inches(5.85), Inches(5.50), fill_color=C_BG, accent_left_color=C_NAVY)
    add_bullets(
        s2, Inches(0.82), Inches(1.45), Inches(5.35), Inches(5.10),
        "İş Problemi: GlobalTel Senaryosu",
        [
            ("Müşteri Kaybı (Customer Churn):", "Mevcut bir abonenin belirli bir dönemde aboneliğini sonlandırması veya rakip operatöre geçmesidir."),
            ("Ekonomik Önemi:", "Yeni müşteri kazanım maliyeti mevcut müşteriyi elde tutma maliyetinden yüksektir; proaktif tutundurma doğrudan gelir kaybını azaltır."),
            ("İkili Sınıflandırma Formülasyonu:", "Hedef değişken Churn iki ayrık değer alır: Kalan Müşteri (No = 0) ve Ayrılan Müşteri (Yes = 1)."),
            ("Temel Hedef:", "Demografik bilgiler, sözleşme türü, abonelik süresi, fatura ve kullanılan hizmetlerden yararlanarak riskli aboneleri açıklanabilir biçimde önceden tespit etmek."),
        ],
        title_color=C_NAVY,
        font_size=13.5,
        space_after=10,
    )

    # Sağ kart: 6 Araştırma Sorusu
    add_card(s2, Inches(6.65), Inches(1.25), Inches(6.13), Inches(5.50), fill_color=C_ACCENT_BG, accent_left_color=C_PETROL)
    tb_q = s2.shapes.add_textbox(Inches(6.92), Inches(1.45), Inches(5.65), Inches(5.15))
    tf_q = tb_q.text_frame
    tf_q.word_wrap = True
    p0 = tf_q.paragraphs[0]
    p0.space_after = Pt(10)
    r0 = p0.add_run()
    r0.text = "Yanıt Aranan 6 Araştırma Sorusu"
    r0.font.name = FONT_MAIN
    r0.font.size = Pt(15.5)
    r0.font.bold = True
    r0.font.color.rgb = C_PETROL

    questions = [
        "1. Müşteri kaybı ile en güçlü ilişkiye sahip değişkenler nelerdir?",
        "2. Farklı sınıflandırma algoritmalarının performansları nasıl değişmektedir?",
        "3. Sınıf dengesizliği model performansını nasıl etkilemektedir?",
        "4. Müşteri kaybı riski taşıyan aboneler ne ölçüde doğru tespit edilebilmektedir?",
        "5. Modelin tahminleri açıklanabilir ve yorumlanabilir mi?",
        "6. GlobalTel, model sonuçlarıyla hangi müşteri gruplarına öncelik vermelidir?",
    ]
    for q in questions:
        pq = tf_q.add_paragraph()
        pq.space_after = Pt(11)
        rq = pq.add_run()
        rq.text = q
        rq.font.name = FONT_MAIN
        rq.font.size = Pt(13.5)
        rq.font.color.rgb = C_TEXT

    add_notes(
        s2,
        "GlobalTel senaryosunda amacımız yalnızca yüksek bir tahmin skoru üretmek değil; hangi müşterinin neden ayrılma riski "
        "taşıdığını açıklayabilen ve pazarlama ekibine somut önceliklendirme sunan bilimsel bir sistem kurmaktır. "
        "Sunum boyunca sağdaki altı araştırma sorusunun her birine veriye dayalı yanıtlar vereceğiz."
    )

    # ==========================================================================
    # SLAYT 3: VERİ SETİ VE SINIF DAĞILIMI (EDA 1)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header_footer(s3, "Veri Seti Özellikleri ve Hedef Değişken Dağılımı", "2. Veri Keşfi (EDA)", 3)

    # Üst 4 KPI kartı
    kpis_s3 = [
        (fmt_int_tr(ds["rows"]), "Toplam Müşteri Kaydı", C_NAVY, C_ACCENT_BG),
        (f"{ds['columns']} Sütun", "19 Özellik + Kimlik + Hedef", C_PETROL, C_ACCENT_BG),
        (f"%{fmt_tr(ds['churn_rate_pct'], 2)}", f"Müşteri Kayıp Oranı ({fmt_int_tr(ds['churn_yes_count'])} Yes)", C_ORANGE, C_ORANGE_BG),
        ("0 Tekrar", "Tekil Müşteri & Temiz Kayıt", C_NAVY, C_CARD),
    ]
    for i, (val, lbl, clr, bg) in enumerate(kpis_s3):
        add_kpi_card(s3, Inches(0.55 + i * 3.12), Inches(1.20), Inches(2.92), Inches(1.12), val, lbl, clr, bg)

    # Sol metin kartı
    add_card(s3, Inches(0.55), Inches(2.52), Inches(5.85), Inches(4.28), fill_color=C_BG, accent_left_color=C_PETROL)
    add_bullets(
        s3, Inches(0.80), Inches(2.70), Inches(5.40), Inches(3.95),
        "Veri Kaynağı ve Kalite Kontrolleri",
        [
            ("Orijinal Veri Seti:", "IBM Telco Customer Churn (WA_Fn-UseC_-Telco-Customer-Churn.csv; Kaggle / resmi IBM GitHub deposu)."),
            ("Kapsam Notu:", "Tarihsel ve örnek (sample) bir veri setidir; güncel bir operatörün gerçek zamanlı abonelerini temsil etmez."),
            ("Sınıf Dengesizliği:", "5.174 kalan (%73,46) vs 1.869 ayrılan (%26,54) — yaklaşık 2,77:1 oranı nedeniyle Accuracy tek başına yetersizdir."),
            ("TotalCharges Bulgusu:", "Ham veride metin (object) tipindedir; 11 kayıtta boş metin (' ') tespit edilmiştir ve tamamı tenure = 0 olan yeni abonelere aittir."),
            ("Veri Sızıntısı Önlemi:", "İlişkisel EDA yalnızca %80 eğitim kümesi (n = 5.634) üzerinde yapılmıştır."),
        ],
        title_color=C_NAVY,
        font_size=12.5,
        space_after=8,
    )

    # Sağ grafik: fig01
    add_card(s3, Inches(6.60), Inches(2.52), Inches(6.18), Inches(4.28), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s3, FIGURES_DIR / "fig01_churn_distribution.png", Inches(6.72), Inches(2.62), Inches(5.94), Inches(4.08))

    add_notes(
        s3,
        "Veri setimiz 7.043 müşteri ve 21 sütundan oluşuyor. Tekrarlanan kayıt veya müşteri kimliği yok. "
        "Ancak iki önemli kritik nokta var: Birincisi %26,54'lük sınıf dengesizliği — bu yüzden sadece Accuracy'ye bakmak yanıltıcı olur. "
        "İkincisi TotalCharges sütunundaki 11 boş karakter; bunların tamamı henüz 0 aylık yeni aboneler olduğu için satır silmedik."
    )

    # ==========================================================================
    # SLAYT 4: EDA — SÖZLEŞME TÜRÜ VE ABONELİK SÜRESİ
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header_footer(s4, "Keşifsel Analiz: Sözleşme Türü ve Abonelik Süresi", "2. Veri Keşfi (EDA)", 4)

    # İki grafik yan yana
    add_card(s4, Inches(0.55), Inches(1.18), Inches(6.00), Inches(4.25), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s4, FIGURES_DIR / "fig02_contract_churn.png", Inches(0.65), Inches(1.26), Inches(5.80), Inches(4.08))

    add_card(s4, Inches(6.78), Inches(1.18), Inches(6.00), Inches(4.25), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s4, FIGURES_DIR / "fig03_tenure_churn.png", Inches(6.88), Inches(1.26), Inches(5.80), Inches(4.08))

    # Alt bulgu kutuları
    add_card(s4, Inches(0.55), Inches(5.60), Inches(6.00), Inches(1.25), fill_color=C_ORANGE_BG, accent_left_color=C_ORANGE)
    add_bullets(
        s4, Inches(0.78), Inches(5.70), Inches(5.60), Inches(1.08),
        "",
        [
            ("Sözleşme Türü (χ² = 952,31, p < 0,001):", f"Aydan aya abonelerde kayıp %{fmt_tr(rates['Contract']['Month-to-month']['churn_rate_pct'], 2)} iken 1 yıllıkta %{fmt_tr(rates['Contract']['One year']['churn_rate_pct'], 2)}, 2 yıllıkta yalnızca %{fmt_tr(rates['Contract']['Two year']['churn_rate_pct'], 2)}'dir."),
        ],
        font_size=12,
        space_after=2,
    )

    add_card(s4, Inches(6.78), Inches(5.60), Inches(6.00), Inches(1.25), fill_color=C_ACCENT_BG, accent_left_color=C_PETROL)
    add_bullets(
        s4, Inches(7.01), Inches(5.70), Inches(5.60), Inches(1.08),
        "",
        [
            ("Abonelik Süresi (Mann-Whitney p < 0,001):", f"Ayrılan müşterilerin medyan süresi {fmt_tr(num_eda['tenure']['yes_median'], 0)} ay, kalanların {fmt_tr(num_eda['tenure']['no_median'], 0)} aydır. İlk 6 ayda kayıp %50'yi aşmaktadır."),
        ],
        font_size=12,
        space_after=2,
    )

    add_notes(
        s4,
        "Eğitim kümesi üzerinde yaptığımız keşifsel analizde en çarpıcı iki bulgu sözleşme türü ve abonelik süresinde ortaya çıktı. "
        "Aydan aya sözleşmesi olan abonelerin %42,75'i ayrılırken, 2 yıllık sözleşmelerde bu oran %2,87'ye düşüyor. "
        "Benzer şekilde ayrılan müşterilerin yarısı ilk 10 ay içinde şirketten kopuyor."
    )

    # ==========================================================================
    # SLAYT 5: EDA — HİZMETLER, ÖDEME YÖNTEMİ VE AYLIK ÜCRETLER
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header_footer(s5, "Keşifsel Analiz: Hizmetler, Ödeme Kanalı ve Ücretler", "2. Veri Keşfi (EDA)", 5)

    # Sol grafik: fig07
    add_card(s5, Inches(0.55), Inches(1.18), Inches(7.05), Inches(5.65), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s5, FIGURES_DIR / "fig07_tech_support_profile_churn.png", Inches(0.65), Inches(1.26), Inches(6.85), Inches(5.48))

    # Sağ 4 bulgu kartı + uyarı
    right_cards = [
        (f"%{fmt_tr(rates['PaymentMethod']['Electronic check']['churn_rate_pct'], 2)}", "Elektronik Çek Kullananlarda Kayıp (Otomatik ödemelerde ~%15–16)", C_ORANGE, C_ORANGE_BG),
        (f"%{fmt_tr(rates['InternetService']['Fiber optic']['churn_rate_pct'], 2)}", "Fiber Optik Abonelerinde Kayıp (DSL: %18,69 | İnternet Yok: %7,25)", C_ORANGE, C_ORANGE_BG),
        (f"%{fmt_tr(rates['TechSupport']['No']['churn_rate_pct'], 2)} / %{fmt_tr(rates['OnlineSecurity']['No']['churn_rate_pct'], 2)}", "Teknik Destek / Güvenlik Olmayanlarda Kayıp (Olanlarda ~%14–15)", C_PETROL, C_ACCENT_BG),
        (f"{fmt_tr(num_eda['MonthlyCharges']['yes_median'], 2)}$ vs {fmt_tr(num_eda['MonthlyCharges']['no_median'], 2)}$", "Ayrılan vs Kalan Medyan Aylık Ücret (Mann-Whitney p < 0,001)", C_NAVY, C_CARD),
    ]
    for i, (v, l, c, bg) in enumerate(right_cards):
        add_kpi_card(s5, Inches(7.85), Inches(1.18 + i * 1.18), Inches(4.93), Inches(1.06), v, l, c, bg)

    # Metodolojik not
    add_card(s5, Inches(7.85), Inches(5.92), Inches(4.93), Inches(0.91), fill_color=C_BG, accent_left_color=C_NAVY)
    tb_note = s5.shapes.add_textbox(Inches(8.05), Inches(6.00), Inches(4.65), Inches(0.75))
    tf_n = tb_note.text_frame
    tf_n.word_wrap = True
    pn = tf_n.paragraphs[0]
    rn1 = pn.add_run()
    rn1.text = "İstatistiksel Not: "
    rn1.font.name = FONT_MAIN
    rn1.font.size = Pt(10.5)
    rn1.font.bold = True
    rn1.font.color.rgb = C_NAVY
    rn2 = pn.add_run()
    rn2.text = "Gözlenen tüm farklar güçlü istatistiksel ilişki gösterir; tek başına nedensellik kanıtlamaz."
    rn2.font.name = FONT_MAIN
    rn2.font.size = Pt(10.5)
    rn2.font.color.rgb = C_TEXT

    add_notes(
        s5,
        "Hizmet ve fatura boyutunda dört net örüntü dikkat çekiyor: Elektronik çekle ödeme yapanlarda kayıp %45,74'e çıkıyor. "
        "Fiber optik aboneleri DSL abonelerinin iki katından fazla ayrılıyor. Teknik destek veya çevrimiçi güvenlik almayan "
        "internet abonelerinde kayıp %41'in üzerinde iken bu eklentilere sahip abonelerde %15 civarına iniyor."
    )

    # ==========================================================================
    # SLAYT 6: VERİ ÖN İŞLEME, ÖZELLİK MÜHENDİSLİĞİ VE SINIF DENGESİZLİĞİ
    # ==========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header_footer(s6, "Veri Ön İşleme Pipeline'ı, Özellik Mühendisliği ve Sınıf Dengesizliği", "3. Veri Ön İşleme", 6)

    # Üstte 5 adımlık yatay akış şeması
    steps = [
        ("1. Temizleme", "TotalCharges → sayısal\n0 satır kaybı (11 NaN)"),
        ("2. Kodlama", "customerID çıkarıldı\nChurn: No=0, Yes=1"),
        ("3. Katmanlı Ayrım", "%80 Eğitim (5.634)\n%20 Test (1.409)"),
        ("4. ColumnTransformer", "SimpleImputer + OHE\nLR için StandardScaler"),
        ("5. Sızıntı Koruması", "Tüm öğrenme yalnızca\neğitim katlarında"),
    ]
    for i, (st_t, st_d) in enumerate(steps):
        sx = Inches(0.55 + i * 2.48)
        box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx, Inches(1.20), Inches(2.26), Inches(1.18))
        box.adjustments[0] = 0.08
        box.fill.solid()
        box.fill.fore_color.rgb = C_NAVY if i in (0, 2, 4) else C_PETROL
        box.line.fill.background()
        tb = s6.shapes.add_textbox(sx + Inches(0.10), Inches(1.28), Inches(2.06), Inches(1.02))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        r1 = p1.add_run()
        r1.text = st_t
        r1.font.name = FONT_MAIN
        r1.font.size = Pt(11.5)
        r1.font.bold = True
        r1.font.color.rgb = C_WHITE
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(4)
        r2 = p2.add_run()
        r2.text = st_d
        r2.font.name = FONT_MAIN
        r2.font.size = Pt(10)
        r2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

        if i < 4:
            arr = s6.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, sx + Inches(2.29), Inches(1.68), Inches(0.16), Inches(0.22))
            arr.fill.solid()
            arr.fill.fore_color.rgb = C_ORANGE
            arr.line.fill.background()

    # Alt sol: Özellik Mühendisliği Deneyi
    add_card(s6, Inches(0.55), Inches(2.62), Inches(5.65), Inches(4.20), fill_color=C_BG, accent_left_color=C_PETROL)
    add_bullets(
        s6, Inches(0.80), Inches(2.80), Inches(5.20), Inches(3.85),
        "Özellik Mühendisliği Deneyi (5-Katlı CV)",
        [
            ("Test Edilen 7 Türetilmiş Özellik:", "Toplam hizmet sayısı, güvenlik/destek sayısı, otomatik ödeme, uzun sözleşme, süre dilimi, normalize aylık ücret ve hizmet başı ücret."),
            ("Nesnel Çapraz Doğrulama Testi:", "Random Forest CV F1: 0,6356 → 0,6280; Lojistik Regresyon: 0,6286 → 0,6276; Gradient Boosting: 0,5902 → 0,5685."),
            ("Bilimsel Karar (Yalınlık İlkesi):", "Yeni özellikler orijinal sütunlarla yüksek bilgi örtüşmesi nedeniyle F1 skorunu iyileştirmediğinden nihai modelde orijinal 19 özellik ile devam edilmiştir."),
        ],
        title_color=C_PETROL,
        font_size=12.2,
        space_after=10,
    )

    # Alt sağ: Sınıf Dengesizliği Tablosu
    add_card(s6, Inches(6.45), Inches(2.62), Inches(6.33), Inches(4.20), fill_color=C_WHITE, border_color=C_BORDER)
    tb_im = s6.shapes.add_textbox(Inches(6.68), Inches(2.76), Inches(5.90), Inches(0.40))
    p_im = tb_im.text_frame.paragraphs[0]
    r_im = p_im.add_run()
    r_im.text = "Sınıf Dengesizliği Analizi: Ağırlıksız vs Balanced (5-Katlı CV)"
    r_im.font.name = FONT_MAIN
    r_im.font.size = Pt(13.5)
    r_im.font.bold = True
    r_im.font.color.rgb = C_NAVY

    imb_rows = data["class_imbalance_cv"]
    tbl_shape = s6.shapes.add_table(len(imb_rows) + 1, 5, Inches(6.65), Inches(3.22), Inches(5.95), Inches(2.55))
    tbl = tbl_shape.table
    headers = ["Model", "Ağırlık", "Recall", "Precision", "CV F1"]
    for j, h in enumerate(headers):
        tbl.cell(0, j).text = h
    for i, r in enumerate(imb_rows, start=1):
        tbl.cell(i, 0).text = r["Model"].replace(" (max_depth=5)", "").replace(" (max_depth=10)", "")
        tbl.cell(i, 1).text = "None" if "None" in r["Sınıf Ağırlığı"] else "balanced"
        tbl.cell(i, 2).text = fmt_tr(r["CV Recall"])
        tbl.cell(i, 3).text = fmt_tr(r["CV Precision"])
        tbl.cell(i, 4).text = fmt_tr(r["CV F1"])
    style_table(tbl, [Inches(1.95), Inches(1.00), Inches(1.00), Inches(1.00), Inches(1.00)], header_bg=C_NAVY, font_size=10.5)

    tb_im_note = s6.shapes.add_textbox(Inches(6.68), Inches(5.92), Inches(5.90), Inches(0.80))
    tf_in = tb_im_note.text_frame
    tf_in.word_wrap = True
    pin = tf_in.paragraphs[0]
    rin = pin.add_run()
    rin.text = "Sonuç: class_weight='balanced' tüm modellerde Recall'u +24–26 puan, CV F1'i +0,036–0,055 puan artırmıştır. Test verisine hiçbir örnekleme uygulanmamıştır."
    rin.font.name = FONT_MAIN
    rin.font.size = Pt(11)
    rin.font.color.rgb = C_TEXT

    add_notes(
        s6,
        "Veri sızıntısını tamamen engellemek için imputer, one-hot encoder ve scaler adımlarının tamamını scikit-learn Pipeline içine gömdük. "
        "Ayrıca 7 yeni özellik ürettik ancak 5 katlı çapraz doğrulamada F1 skorunu artırmadıkları için dürüst bir bilimsel kararla bunları modele eklemedik. "
        "Sınıf dengesizliğinde ise class_weight='balanced' yaklaşımının Recall ve F1 skorunu belirgin biçimde yükselttiğini doğruladık."
    )

    # ==========================================================================
    # SLAYT 7: MODEL GELİŞTİRME VE KARŞILAŞTIRMA TABLOSU
    # ==========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header_footer(s7, "Model Geliştirme, Hiperparametre Optimizasyonu ve Karşılaştırma", "4. Modelleme ve Seçim", 7)

    # Karşılaştırma Tablosu (tam genişlik)
    comp_rows = data["model_comparison"]
    t7_shape = s7.shapes.add_table(len(comp_rows) + 1, 9, Inches(0.55), Inches(1.22), Inches(12.23), Inches(3.25))
    t7 = t7_shape.table
    h7 = ["Model", "CV F1 (Ort. ± Std)", "Test Acc.", "Test Prec.", "Test Recall", "Test F1", "Test ROC-AUC", "Test AP", "Süre (sn)"]
    for j, h in enumerate(h7):
        t7.cell(0, j).text = h
    best_row_idx = None
    for i, r in enumerate(comp_rows, start=1):
        is_best = r["Model"] == data["selected_model"]
        if is_best:
            best_row_idx = i
        t7.cell(i, 0).text = f"{r['Model']}  ★" if is_best else r["Model"]
        t7.cell(i, 1).text = f"{fmt_tr(r['CV F1 Ort.'])} ± {fmt_tr(r['CV F1 Std.'])}"
        t7.cell(i, 2).text = fmt_tr(r["Test Accuracy"])
        t7.cell(i, 3).text = fmt_tr(r["Test Precision"])
        t7.cell(i, 4).text = fmt_tr(r["Test Recall"])
        t7.cell(i, 5).text = fmt_tr(r["Test F1"])
        t7.cell(i, 6).text = fmt_tr(r["Test ROC-AUC"])
        t7.cell(i, 7).text = fmt_tr(r["Test Average Precision"])
        t7.cell(i, 8).text = fmt_tr(r["Eğitim Süresi (sn)"], 3)

    style_table(
        t7,
        [Inches(2.35), Inches(1.88), Inches(1.10), Inches(1.10), Inches(1.15), Inches(1.05), Inches(1.30), Inches(1.15), Inches(1.15)],
        header_bg=C_NAVY,
        font_size=11,
        highlight_row_idx=best_row_idx,
    )

    # Alt sol: Seçim Gerekçesi
    add_card(s7, Inches(0.55), Inches(4.72), Inches(6.05), Inches(2.10), fill_color=C_ACCENT_BG, accent_left_color=C_PETROL)
    add_bullets(
        s7, Inches(0.80), Inches(4.86), Inches(5.60), Inches(1.85),
        "Nihai Model Seçimi: Optimize Edilmiş Random Forest",
        [
            ("Test Sızıntısız Seçim:", "Model seçimi test kümesine bakılmadan en yüksek 5-katlı CV F1 (0,6343 ± 0,0121) ve en düşük varyans kriteriyle yapıldı."),
            ("Genelleme Tutarlılığı:", "CV F1 (0,6343) ile Test F1 (0,6346) neredeyse birebir örtüşmektedir."),
            ("Hiperparametreler:", "n_estimators=300, max_depth=10, min_samples_leaf=8, class_weight='balanced'."),
        ],
        title_color=C_PETROL,
        font_size=11.8,
        space_after=5,
    )

    # Alt sağ: Diğer Modellerin Özeti
    add_card(s7, Inches(6.78), Inches(4.72), Inches(6.00), Inches(2.10), fill_color=C_BG, accent_left_color=C_NAVY)
    add_bullets(
        s7, Inches(7.02), Inches(4.86), Inches(5.58), Inches(1.85),
        "Diğer Aday Modellerin Karşılaştırmalı Değerlendirmesi",
        [
            ("Dummy Classifier:", "%73,46 Accuracy'ye karşın F1 = 0,0000; referans alt sınırı."),
            ("Gradient Boosting:", "En yüksek ROC-AUC (0,8467) ve AP (0,6657); ancak 0,50 eşiğinde düşük Recall (%51,87)."),
            ("Lojistik Regresyon & Karar Ağacı:", "Hızlı (0,05–0,09 sn), neredeyse sıfır aşırı öğrenme ve %78+ Recall ile güçlü alternatifler."),
        ],
        title_color=C_NAVY,
        font_size=11.8,
        space_after=5,
    )

    add_notes(
        s7,
        "Beş modeli aynı 5 katlı StratifiedKFold bölümlerinde karşılaştırdık ve GridSearchCV ile F1 metriğini optimize ettik. "
        "Optimize edilmiş Random Forest, 0,6343 CV F1 ve en düşük standart sapmayla birinci oldu; test kümesinde de 0,6346 F1 "
        "elde ederek mükemmel genelleme tutarlılığı gösterdi. Gradient Boosting en yüksek ROC-AUC'ye ulaşsa da 0,50 eşiğinde "
        "ayrılan müşterilerin neredeyse yarısını kaçırdı."
    )

    # ==========================================================================
    # SLAYT 8: PERFORMANS GRAFİKLERİ (ROC, PR VE CONFUSION MATRIX)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header_footer(s8, "Test Kümesi Performansı: ROC, Precision-Recall ve Hata Analizi", "5. Model Değerlendirme", 8)

    # Üstte ROC ve PR eğrileri
    add_card(s8, Inches(0.55), Inches(1.16), Inches(12.23), Inches(4.22), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s8, FIGURES_DIR / "fig12_roc_pr_curves.png", Inches(0.70), Inches(1.22), Inches(11.93), Inches(4.10))

    # Altta Random Forest Confusion Matrix 4'lü kart şeridi
    cm_cards = [
        (f"TP = {rf_cm['TP']}", "Doğru Tespit Edilen Kayıp\n(Recall = %77,54)", C_PETROL, C_ACCENT_BG),
        (f"FN = {rf_cm['FN']}", "Kaçırılan Kayıp Müşteri\n(Müdahale Fırsatı Kaçtı)", C_ORANGE, C_ORANGE_BG),
        (f"FP = {rf_cm['FP']}", "Yanlış Risk Alarmı\n(Precision = %53,70)", C_NAVY, C_CARD),
        (f"TN = {rf_cm['TN']}", "Doğru Sınıflanan Kalan\n(Specificity = %75,85)", C_NAVY, C_CARD),
    ]
    for i, (val, lbl, clr, bg) in enumerate(cm_cards):
        add_kpi_card(s8, Inches(0.55 + i * 3.12), Inches(5.54), Inches(2.92), Inches(1.30), val, lbl, clr, bg)

    add_notes(
        s8,
        "Test kümesindeki 1.409 müşterinin 374'ü gerçekte ayrılmış durumda. Nihai Random Forest modelimiz bu 374 müşterinin "
        "290'ını (%77,54) başarıyla yakalıyor, 84'ünü kaçırıyor ve 250 yanlış alarm üretiyor. ROC-AUC değeri 0,8443, "
        "dengesiz veride çok daha bilgilendirici olan Average Precision değeri ise temel oran 0,265'in 2,5 katı olarak 0,6554."
    )

    # ==========================================================================
    # SLAYT 9: AÇIKLANABİLİR YAPAY ZEKÂ (XAI / SHAP)
    # ==========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header_footer(s9, "Açıklanabilir Yapay Zekâ (XAI): En Etkili Müşteri Kaybı Faktörleri", "6. Açıklanabilirlik (XAI)", 9)

    # Üstte fig14 (3 panelli XAI karşılaştırması)
    add_card(s9, Inches(0.55), Inches(1.16), Inches(12.23), Inches(3.98), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s9, FIGURES_DIR / "fig14_global_xai_comparison.png", Inches(0.65), Inches(1.22), Inches(12.03), Inches(3.86))

    # Altta En Etkili 3 Faktör Kartları
    top3_cards = [
        ("1. Sözleşme Türü (Contract)", f"Mean |SHAP|: {fmt_tr(top_shap[0]['mean_abs_shap'])}  |  Perm F1: {fmt_tr(top_perm[0]['mean_f1_drop'])}\nAydan aya sözleşme riski en çok artıran, 2 yıllık sözleşme en çok koruyan etkendir.", C_ORANGE, C_ORANGE_BG),
        ("2. İnternet Hizmeti (InternetService)", f"Mean |SHAP|: {fmt_tr(top_shap[1]['mean_abs_shap'])}  |  Perm F1: {fmt_tr(top_perm[2]['mean_f1_drop'])}\nFiber optik aboneliği yüksek pozitif risk katkısı, internetsiz paketler düşük risk üretir.", C_PETROL, C_ACCENT_BG),
        ("3. Süre (tenure) & Güvenlik / Destek", f"SHAP: OnlineSecurity ({fmt_tr(top_shap[2]['mean_abs_shap'])}), tenure ({fmt_tr(top_shap[3]['mean_abs_shap'])}), TechSupport ({fmt_tr(top_shap[4]['mean_abs_shap'])}).\nKısa abonelik süresi ve eklenti yokluğu ayrılma riskini büyütür.", C_NAVY, C_CARD),
    ]
    for i, (t_head, t_body, clr, bg) in enumerate(top3_cards):
        cx = Inches(0.55 + i * 4.16)
        add_card(s9, cx, Inches(5.30), Inches(3.92), Inches(1.55), fill_color=bg, accent_left_color=clr)
        tb = s9.shapes.add_textbox(cx + Inches(0.18), Inches(5.40), Inches(3.64), Inches(1.38))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        r1 = p1.add_run()
        r1.text = t_head
        r1.font.name = FONT_MAIN
        r1.font.size = Pt(12.5)
        r1.font.bold = True
        r1.font.color.rgb = clr
        p2 = tf.add_paragraph()
        p2.space_before = Pt(4)
        r2 = p2.add_run()
        r2.text = t_body
        r2.font.name = FONT_MAIN
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = C_TEXT

    add_notes(
        s9,
        "Modelin kara kutu kalmaması için dört farklı açıklanabilirlik yöntemini — SHAP TreeExplainer, Permutation Importance, "
        "RF Gini ve Lojistik Regresyon yönlü katsayılarını — birlikte inceledik. Tüm yöntemler tutarlı biçimde en etkili üç "
        "faktörü işaret ediyor: 1) Sözleşme türü, 2) İnternet hizmeti türü (özellikle fiber optik), 3) Abonelik süresi ile "
        "çevrimiçi güvenlik ve teknik destek eklentileri."
    )

    # ==========================================================================
    # SLAYT 10: BİREYSEL RİSK ANALİZİ VE OLASILIK KALİBRASYONU
    # ==========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header_footer(s10, "Bireysel Müşteri Risk Analizi (SHAP Waterfall) ve Kalibrasyon", "6. Açıklanabilirlik (XAI)", 10)

    # Sol: fig17 SHAP Waterfall
    add_card(s10, Inches(0.55), Inches(1.18), Inches(6.45), Inches(5.65), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s10, FIGURES_DIR / "fig17_shap_waterfall_high_risk.png", Inches(0.65), Inches(1.26), Inches(6.25), Inches(5.48))

    # Sağ üst: 3 Anonim Müşteri Örneği Tablosu
    tb_c10 = s10.shapes.add_textbox(Inches(7.22), Inches(1.20), Inches(5.55), Inches(0.38))
    p_c10 = tb_c10.text_frame.paragraphs[0]
    r_c10 = p_c10.add_run()
    r_c10.text = "Test Kümesinden 3 Anonim Müşteri Profili"
    r_c10.font.name = FONT_MAIN
    r_c10.font.size = Pt(14)
    r_c10.font.bold = True
    r_c10.font.color.rgb = C_NAVY

    t10_shape = s10.shapes.add_table(4, 5, Inches(7.22), Inches(1.64), Inches(5.56), Inches(2.55))
    t10 = t10_shape.table
    for j, h in enumerate(["Profil", "Sözleşme / Süre", "Hizmet", "Risk Skoru", "Gerçek"]):
        t10.cell(0, j).text = h
    for i, c in enumerate(cases, start=1):
        t10.cell(i, 0).text = c["Risk Profili"].replace(" Tahmini", "")
        t10.cell(i, 1).text = f"{c['Sözleşme']}\n({c['Süre (Ay)']} ay)"
        t10.cell(i, 2).text = f"{c['İnternet']}\nDestek: {c['Teknik Destek']}"
        t10.cell(i, 3).text = fmt_tr(c["Tahmini Risk Skoru"], 3)
        t10.cell(i, 4).text = c["Gerçek Sınıf"]
    style_table(t10, [Inches(1.22), Inches(1.38), Inches(1.26), Inches(0.88), Inches(0.82)], header_bg=C_PETROL, font_size=9.8, highlight_row_idx=3)

    # Sağ alt: Olasılık Kalibrasyonu Kutusu
    add_card(s10, Inches(7.22), Inches(4.40), Inches(5.56), Inches(2.43), fill_color=C_ORANGE_BG, accent_left_color=C_ORANGE)
    add_bullets(
        s10, Inches(7.45), Inches(4.54), Inches(5.18), Inches(2.20),
        "Olasılık Kalibrasyonu ve Yorumlama Kuralı",
        [
            ("Brier Score Karşılaştırması:", f"Random Forest = {fmt_tr(rf['Test Brier Score'])}, Lojistik Regresyon = {fmt_tr(lr['Test Brier Score'])}, Gradient Boosting = {fmt_tr(gb['Test Brier Score'])}."),
            ("Neden Sapma Var?", "class_weight='balanced' kullanımı taban riski %26,5'ten ~%50'ye kaydırdığı için ham skorlar gerçek olasılığın üzerindedir."),
            ("Doğru Kullanım:", "Çıktılar mutlak olasılık yerine sıralama/önceliklendirme risk skoru olarak kullanılmalı; kesin olasılık gerekirse eğitimde CalibratedClassifierCV uygulanmalıdır."),
        ],
        title_color=C_NAVY,
        font_size=11,
        space_after=5,
    )

    add_notes(
        s10,
        "Sol tarafta yüksek riskli bir test müşterisi için SHAP Waterfall grafiğini görüyoruz. Taban değer 0,499'dan başlayarak "
        "aydan aya sözleşme, fiber optik internet, elektronik çek, güvenlik ve teknik destek eksikliği pozitif katkılar ekleyip "
        "risk skorunu 0,849'a taşıyor. Sağ altta ise çok önemli bir bilimsel dürüstlük notumuz var: class_weight='balanced' nedeniyle "
        "Random Forest skorları kalibre olasılık değil, önceliklendirme risk skoru olarak yorumlanmalıdır."
    )

    # ==========================================================================
    # SLAYT 11: KARAR EŞİĞİ VE MALİYET DUYARLI ANALİZ
    # ==========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header_footer(s11, "Karar Eşiği Optimizasyonu ve Maliyet Duyarlı Senaryo Analizi", "7. Karar Destek Analizi", 11)

    # Sol: fig18 Maliyet eğrileri
    add_card(s11, Inches(0.55), Inches(1.18), Inches(6.25), Inches(4.45), fill_color=C_WHITE, border_color=C_BORDER)
    add_picture_fitted(s11, FIGURES_DIR / "fig18_cost_sensitive_analysis.png", Inches(0.65), Inches(1.25), Inches(6.05), Inches(4.30))

    # Sol alt: OOF Eşik bulgusu
    add_card(s11, Inches(0.55), Inches(5.78), Inches(6.25), Inches(1.05), fill_color=C_ACCENT_BG, accent_left_color=C_PETROL)
    tb_t11 = s11.shapes.add_textbox(Inches(0.76), Inches(5.86), Inches(5.90), Inches(0.90))
    tf_t11 = tb_t11.text_frame
    tf_t11.word_wrap = True
    pt11 = tf_t11.paragraphs[0]
    rt1 = pt11.add_run()
    rt1.text = f"OOF F1 Eşik Optimizasyonu (0,50 → {fmt_tr(thr_info['oof_optimal_threshold'], 2)}): "
    rt1.font.name = FONT_MAIN
    rt1.font.size = Pt(11)
    rt1.font.bold = True
    rt1.font.color.rgb = C_PETROL
    rt2 = pt11.add_run()
    rt2.text = (
        f"Testte yakalanan kayıp {thr_def['Tespit Edilen Riskli (TP)']} → {thr_opt['Tespit Edilen Riskli (TP)']} "
        f"(Recall %{fmt_tr(thr_def['Recall']*100, 1)} → %{fmt_tr(thr_opt['Recall']*100, 1)}), "
        f"ancak yanlış alarm {thr_def['Yanlış Alarm (FP)']} → {thr_opt['Yanlış Alarm (FP)']} (+29) artmıştır."
    )
    rt2.font.name = FONT_MAIN
    rt2.font.size = Pt(11)
    rt2.font.color.rgb = C_TEXT

    # Sağ üst: Maliyet Tablosu
    tb_m11 = s11.shapes.add_textbox(Inches(7.02), Inches(1.20), Inches(5.75), Inches(0.42))
    p_m11 = tb_m11.text_frame.paragraphs[0]
    r_m11 = p_m11.add_run()
    r_m11.text = "Total Cost = (FN × C_FN) + (FP × C_FP) Senaryoları"
    r_m11.font.name = FONT_MAIN
    r_m11.font.size = Pt(13.5)
    r_m11.font.bold = True
    r_m11.font.color.rgb = C_NAVY

    t11_shape = s11.shapes.add_table(5, 6, Inches(7.02), Inches(1.68), Inches(5.76), Inches(2.90))
    t11 = t11_shape.table
    for j, h in enumerate(["Oran", "OOF Eşik", "FN / FP", "Recall", "Maliyet (Opt/0,50)", "Fark"]):
        t11.cell(0, j).text = h
    for i, r in enumerate(cost_scenarios, start=1):
        t11.cell(i, 0).text = r["Maliyet Oranı (C_FN : C_FP)"]
        t11.cell(i, 1).text = fmt_tr(r["OOF Optimal Eşik"], 2)
        t11.cell(i, 2).text = f"{r['Test FN (Opt)']} / {r['Test FP (Opt)']}"
        t11.cell(i, 3).text = fmt_tr(r["Test Recall (Opt)"])
        t11.cell(i, 4).text = f"{r['Varsayımsal Test Maliyeti (Opt)']} / {r['Varsayımsal Test Maliyeti (0,50)']}"
        t11.cell(i, 5).text = f"{r['Göreceli Maliyet Farkı (%)']:+.1f}%".replace(".", ",")
    style_table(t11, [Inches(0.75), Inches(0.88), Inches(0.95), Inches(0.85), Inches(1.53), Inches(0.80)], header_bg=C_NAVY, font_size=10, highlight_row_idx=4)

    # Sağ alt: Senaryo Uyarısı
    add_card(s11, Inches(7.02), Inches(4.80), Inches(5.76), Inches(2.03), fill_color=C_ORANGE_BG, accent_left_color=C_ORANGE)
    add_bullets(
        s11, Inches(7.25), Inches(4.92), Inches(5.38), Inches(1.82),
        "Karar Yorumu ve Senaryo Varsayımı Uyarısı",
        [
            ("Esnek Çalışma Noktası:", "Müşteri kaybının yanlış alarmdan 5–10 kat maliyetli olduğu durumlarda eşiğin 0,32–0,17'ye çekilmesi varsayımsal maliyeti %9,1–%32,5 azaltmaktadır."),
            ("Varsayım Sınırı:", "Maliyet oranları gerçek şirket finansalları değil, duyarlılık senaryolarıdır; veri setinde CLV veya kampanya dönüşüm oranı bulunmadığından kesin kâr iddiası yapılmaz."),
        ],
        title_color=C_NAVY,
        font_size=11,
        space_after=6,
    )

    add_notes(
        s11,
        "Karar eşiğini test kümesine hiç dokunmadan yalnızca eğitim OOF tahminleri üzerinden optimize ettik. "
        "F1 için 0,46 eşiği yakalama oranını %80,5'e çıkarırken 29 ek yanlış alarm getiriyor. "
        "Ek akademik katkı olarak dört varsayımsal maliyet oranı inceledik: Kayıp maliyeti yüksekse eşiği aşağı çekmek "
        "varsayımsal toplam maliyeti %32,5'e kadar düşürebiliyor."
    )

    # ==========================================================================
    # SLAYT 12: İŞ ÖNERİLERİ, SINIRLILIKLAR VE SONUÇ
    # ==========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header_footer(s12, "GlobalTel İş Önerileri, Sınırlılıklar ve Genel Sonuç", "8. Sonuç ve Öneriler", 12)

    # Sol: 3 İş Önerisi
    add_card(s12, Inches(0.55), Inches(1.20), Inches(6.25), Inches(4.45), fill_color=C_ACCENT_BG, accent_left_color=C_PETROL)
    add_bullets(
        s12, Inches(0.80), Inches(1.38), Inches(5.80), Inches(4.15),
        "GlobalTel İçin Veriye Dayalı 3 Somut Öneri",
        [
            ("1. Sözleşme Geçiş Programı:", "Aydan aya abonelerde (%42,75 kayıp) yüksek risk skorlu gruba 1–2 yıllık taahhüt geçişinde kademeli sadakat avantajı ve fiyat sabitleme sunulması."),
            ("2. Fiber + Teknik Destek / Güvenlik Paketi:", "Fiber optik (%42,09) ve destek/güvenliksiz (%41,75–41,94) yüksek faturalı abonelere sınırlı süreli ücretsiz destek/güvenlik denemesi ve proaktif kalite araması."),
            ("3. İlk 12 Ay Onboarding & Otomatik Ödeme:", "Ayrılanların yarısı ilk 10 ayda kaybediliyor; 30/60/90. gün memnuniyet takibi ve elektronik çek (%45,74) kullanıcılarına otomatik ödeme teşviki."),
        ],
        title_color=C_PETROL,
        font_size=12.5,
        space_after=11,
    )

    # Sağ: Sınırlılıklar ve Gelecek Çalışmalar
    add_card(s12, Inches(7.02), Inches(1.20), Inches(5.76), Inches(4.45), fill_color=C_BG, accent_left_color=C_NAVY)
    add_bullets(
        s12, Inches(7.25), Inches(1.38), Inches(5.35), Inches(4.15),
        "Sınırlılıklar ve Gelecek Çalışmalar",
        [
            ("Tekil & Tarihsel Veri:", "Örnek IBM veri seti farklı pazarlara doğrudan genellenemez."),
            ("Zamansal Takip Eksikliği:", "Kesitsel veride concept drift ölçülemez; üretimde out-of-time doğrulama şarttır."),
            ("Korelasyon ≠ Nedensellik:", "Kampanyaların gerçek etkisi mutlaka kontrollü A/B testleriyle doğrulanmalıdır."),
            ("Gelecek Adımlar:", "Post-hoc olasılık kalibrasyonu (CalibratedClassifierCV), sağkalım analizi (Survival Analysis) ve Uplift Modeling."),
        ],
        title_color=C_NAVY,
        font_size=12.3,
        space_after=10,
    )

    # Alt kapanış bandı
    closing = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(5.85), Inches(12.23), Inches(0.98))
    closing.adjustments[0] = 0.08
    closing.fill.solid()
    closing.fill.fore_color.rgb = C_NAVY
    closing.line.fill.background()
    tb_cl = s12.shapes.add_textbox(Inches(0.80), Inches(5.96), Inches(11.73), Inches(0.78))
    tf_cl = tb_cl.text_frame
    tf_cl.word_wrap = True
    pcl1 = tf_cl.paragraphs[0]
    pcl1.alignment = PP_ALIGN.CENTER
    rcl1 = pcl1.add_run()
    rcl1.text = "Dinlediğiniz İçin Teşekkür Ederiz — Sorularınız?"
    rcl1.font.name = FONT_MAIN
    rcl1.font.size = Pt(17)
    rcl1.font.bold = True
    rcl1.font.color.rgb = C_WHITE

    pcl2 = tf_cl.add_paragraph()
    pcl2.alignment = PP_ALIGN.CENTER
    pcl2.space_before = Pt(3)
    rcl2 = pcl2.add_run()
    rcl2.text = f"{STUDENT_NAMES}  |  Optimize Random Forest: Test Recall %77,54 • Test F1 0,6346 • Test ROC-AUC 0,8443"
    rcl2.font.name = FONT_MAIN
    rcl2.font.size = Pt(11)
    rcl2.font.color.rgb = C_ORANGE

    add_notes(
        s12,
        "Özetle; veri sızıntısından arındırılmış, tekrarlanabilir ve açıklanabilir bir müşteri kaybı tahmin sistemi geliştirdik. "
        "GlobalTel için üç somut önerimiz sözleşme geçişi, fiber paketlerde destek/güvenlik entegrasyonu ve ilk 12 ay erken uyum "
        "ile otomatik ödeme teşvikidir. Elbette bu önerilerin gerçek etkisini A/B testleriyle doğrulamak gerekir. "
        "Dinlediğiniz için teşekkür ederiz, sorularınızı yanıtlamaktan memnuniyet duyarız."
    )

    prs.save(str(PPTX_OUTPUT))
    print(f"Sunum başarıyla oluşturuldu: {PPTX_OUTPUT} (toplam {len(prs.slides)} slayt)")


if __name__ == "__main__":
    generate_presentation()
