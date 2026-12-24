"""
Programatik olarak Notebook deney çıktılarından (results/evaluation_metrics.json)
en fazla 3 sayfalık akademik A4 PDF raporunu (ad_soyad_bitirme_projesi.pdf) üretir.
"""
import json
from pathlib import Path
import matplotlib

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)
from PIL import Image as PILImage


PROJECT_DIR = Path(__file__).resolve().parent.parent
RESULTS_JSON = PROJECT_DIR / "results" / "evaluation_metrics.json"
FIGURES_DIR = PROJECT_DIR / "figures"
PDF_OUTPUT = PROJECT_DIR / "mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf"
STUDENT_NAMES = "Mehmet Mert Kutlukaya ve Beşir Adil Araboğa"

# Renk paleti (Notebook ile birebir uyumlu)
NAVY = colors.HexColor("#1B365D")
PETROL = colors.HexColor("#006D77")
ORANGE = colors.HexColor("#E07A5F")
TEXT_DARK = colors.HexColor("#1E293B")
TEXT_MUTED = colors.HexColor("#475569")
BG_LIGHT = colors.HexColor("#F4F7FA")
BG_ACCENT = colors.HexColor("#EBF4F6")
BORDER = colors.HexColor("#CBD5E1")
ROW_ALT = colors.HexColor("#F8FAFC")


def register_turkish_fonts():
    """Türkçe karakterleri eksiksiz destekleyen TrueType yazı tiplerini kaydeder."""
    win_fonts = Path("C:/Windows/Fonts")
    candidates = [
        ("AcademicSans", win_fonts / "calibri.ttf", win_fonts / "calibrib.ttf", win_fonts / "calibrii.ttf", win_fonts / "calibriz.ttf"),
        ("AcademicSans", win_fonts / "arial.ttf", win_fonts / "arialbd.ttf", win_fonts / "ariali.ttf", win_fonts / "arialbi.ttf"),
    ]
    for family, reg, bold, ital, bi in candidates:
        if reg.exists() and bold.exists():
            pdfmetrics.registerFont(TTFont(family, str(reg)))
            pdfmetrics.registerFont(TTFont(f"{family}-Bold", str(bold)))
            pdfmetrics.registerFont(TTFont(f"{family}-Italic", str(ital if ital.exists() else reg)))
            pdfmetrics.registerFont(TTFont(f"{family}-BoldItalic", str(bi if bi.exists() else bold)))
            pdfmetrics.registerFontFamily(
                family,
                normal=family,
                bold=f"{family}-Bold",
                italic=f"{family}-Italic",
                boldItalic=f"{family}-BoldItalic",
            )
            return family

    # Platform bağımsız yedek: Matplotlib ile gelen DejaVuSans
    mpl_ttf = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
    pdfmetrics.registerFont(TTFont("DejaVu", str(mpl_ttf / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(mpl_ttf / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("DejaVu-Italic", str(mpl_ttf / "DejaVuSans-Oblique.ttf")))
    pdfmetrics.registerFont(TTFont("DejaVu-BoldItalic", str(mpl_ttf / "DejaVuSans-BoldOblique.ttf")))
    pdfmetrics.registerFontFamily(
        "DejaVu",
        normal="DejaVu",
        bold="DejaVu-Bold",
        italic="DejaVu-Italic",
        boldItalic="DejaVu-BoldItalic",
    )
    return "DejaVu"


def fmt_tr(val: float, decimals: int = 4) -> str:
    """Ondalık sayıyı Türkçe virgül gösterimiyle biçimlendirir."""
    return f"{val:.{decimals}f}".replace(".", ",")


def fmt_int_tr(val: int) -> str:
    """Tam sayıyı Türkçe binlik nokta ayracıyla biçimlendirir."""
    return f"{int(val):,}".replace(",", ".")


def scaled_image(img_path: Path, max_width: float, max_height: float) -> Image:
    """Görselin en-boy oranını koruyarak verilen kutuya sığdırır."""
    with PILImage.open(img_path) as im:
        w, h = im.size
    ratio = min(max_width / w, max_height / h)
    return Image(str(img_path), width=w * ratio, height=h * ratio)


def build_styles(font_family: str):
    return {
        "title": ParagraphStyle(
            "Title",
            fontName=f"{font_family}-Bold",
            fontSize=13.2,
            leading=16.0,
            textColor=NAVY,
            alignment=TA_LEFT,
            spaceAfter=2,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            fontName=f"{font_family}-Italic",
            fontSize=8.7,
            leading=11.0,
            textColor=TEXT_MUTED,
            alignment=TA_LEFT,
            spaceAfter=4,
        ),
        "meta": ParagraphStyle(
            "Meta",
            fontName=font_family,
            fontSize=8.2,
            leading=10.5,
            textColor=TEXT_DARK,
        ),
        "h1": ParagraphStyle(
            "H1",
            fontName=f"{font_family}-Bold",
            fontSize=10.5,
            leading=13.0,
            textColor=NAVY,
            spaceBefore=6,
            spaceAfter=3,
        ),
        "h2": ParagraphStyle(
            "H2",
            fontName=f"{font_family}-Bold",
            fontSize=9.2,
            leading=11.5,
            textColor=PETROL,
            spaceBefore=4.5,
            spaceAfter=2,
        ),
        "body": ParagraphStyle(
            "Body",
            fontName=font_family,
            fontSize=8.45,
            leading=11.3,
            textColor=TEXT_DARK,
            alignment=TA_JUSTIFY,
            spaceAfter=3.2,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            fontName=font_family,
            fontSize=8.35,
            leading=11.1,
            textColor=TEXT_DARK,
            alignment=TA_JUSTIFY,
            leftIndent=9,
            firstLineIndent=-6,
            spaceAfter=2.2,
        ),
        "caption": ParagraphStyle(
            "Caption",
            fontName=f"{font_family}-Italic",
            fontSize=7.5,
            leading=9.5,
            textColor=TEXT_MUTED,
            alignment=TA_CENTER,
            spaceBefore=1.5,
            spaceAfter=3.5,
        ),
        "callout": ParagraphStyle(
            "Callout",
            fontName=font_family,
            fontSize=8.1,
            leading=10.7,
            textColor=TEXT_DARK,
            alignment=TA_JUSTIFY,
        ),
        "ref": ParagraphStyle(
            "Ref",
            fontName=font_family,
            fontSize=7.4,
            leading=9.6,
            textColor=TEXT_MUTED,
            leftIndent=10,
            firstLineIndent=-10,
            spaceAfter=1.4,
        ),
        "th": ParagraphStyle(
            "TH",
            fontName=f"{font_family}-Bold",
            fontSize=7.5,
            leading=9.2,
            textColor=colors.white,
            alignment=TA_CENTER,
        ),
        "td": ParagraphStyle(
            "TD",
            fontName=font_family,
            fontSize=7.5,
            leading=9.2,
            textColor=TEXT_DARK,
            alignment=TA_CENTER,
        ),
        "td_left": ParagraphStyle(
            "TDLeft",
            fontName=font_family,
            fontSize=7.5,
            leading=9.2,
            textColor=TEXT_DARK,
            alignment=TA_LEFT,
        ),
        "td_bold": ParagraphStyle(
            "TDBold",
            fontName=f"{font_family}-Bold",
            fontSize=7.5,
            leading=9.2,
            textColor=NAVY,
            alignment=TA_CENTER,
        ),
        "td_left_bold": ParagraphStyle(
            "TDLeftBold",
            fontName=f"{font_family}-Bold",
            fontSize=7.5,
            leading=9.2,
            textColor=NAVY,
            alignment=TA_LEFT,
        ),
    }


def make_page_decorator(font_family: str):
    def draw_header_footer(canvas, doc):
        canvas.saveState()
        page_w, page_h = A4
        margin_x = 14 * mm
        # Alt bilgi çizgisi ve sayfa numarası
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(margin_x, 11.5 * mm, page_w - margin_x, 11.5 * mm)
        canvas.setFont(font_family, 7.4)
        canvas.setFillColor(TEXT_MUTED)
        canvas.drawString(
            margin_x,
            8.0 * mm,
            f"Python ile Makine Öğrenmesi — Proje 1: Telekom Müşteri Kaybı Tahmini | {STUDENT_NAMES}",
        )
        canvas.drawRightString(page_w - margin_x, 8.0 * mm, f"Sayfa {doc.page} / 3")
        canvas.restoreState()

    return draw_header_footer


def generate_pdf():
    if not RESULTS_JSON.exists():
        raise FileNotFoundError(
            f"Deney sonuçları bulunamadı: {RESULTS_JSON}. Önce Notebook'u baştan sona çalıştırın."
        )

    with open(RESULTS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    font_family = register_turkish_fonts()
    st = build_styles(font_family)

    margin_x = 14 * mm
    doc = SimpleDocTemplate(
        str(PDF_OUTPUT),
        pagesize=A4,
        leftMargin=margin_x,
        rightMargin=margin_x,
        topMargin=12.5 * mm,
        bottomMargin=14.5 * mm,
        title="Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini",
        author=STUDENT_NAMES,
    )
    usable_w = A4[0] - 2 * margin_x

    # Programatik metrik değişkenleri
    ds = data["dataset"]
    rates = data["eda_train_rates"]
    num_eda = data["eda_train_numeric"]
    comp = {r["Model"]: r for r in data["model_comparison"]}
    rf = comp["Random Forest"]
    lr = comp["Logistic Regression"]
    dt = comp["Decision Tree"]
    gb = comp["Gradient Boosting"]
    dm = comp["Dummy Classifier"]
    rf_cm = data["confusion_matrices"]["Random Forest"]
    thr_info = data["threshold_optimization"]
    thr_def = thr_info["test_comparison"][0]
    thr_opt = thr_info["test_comparison"][1]
    top_shap = data["xai_top_original_shap"]
    top_perm = data["xai_top_permutation_f1"]
    cost_scenarios = data["cost_sensitive_scenarios"]

    story = []

    # ==========================================================================
    # SAYFA 1: PROBLEM, VERİ SETİ VE YÖNTEM
    # ==========================================================================
    header_box = Table(
        [
            [Paragraph(
                "Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini ve Açıklanabilir Risk Analizi",
                st["title"],
            )],
            [Paragraph(
                "Customer Churn Prediction and Explainable Risk Analysis in the Telecommunications Sector Using Machine Learning Methods",
                st["subtitle"],
            )],
            [Paragraph(
                f"<b>Ders:</b> Python ile Makine Öğrenmesi (Proje 1) &nbsp;|&nbsp; "
                f"<b>Öğrenciler:</b> {STUDENT_NAMES}<br/>"
                f"<b>Öğrenme Türü:</b> Gözetimli İkili Sınıflandırma &nbsp;|&nbsp; "
                f"<b>Hedef Değişken:</b> Churn (No=0, Yes=1)",
                st["meta"],
            )],
        ],
        colWidths=[usable_w],
    )
    header_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG_LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
        ("TOPPADDING", (0, 1), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -2), 1),
    ]))
    story.append(header_box)
    story.append(Spacer(1, 3.5 * mm))

    story.append(Paragraph("1. Problem Tanımı ve Araştırmanın Amacı", st["h1"]))
    story.append(Paragraph(
        "Telekomünikasyon sektöründe abonelerin rakip operatörlere geçişi (müşteri kaybı / churn), düzenli abonelik gelirlerini "
        "doğrudan azaltan temel bir işletme riskidir. Bu çalışmada kurgusal GlobalTel şirketinin müşteri tabanında abonelik sonlandırma "
        "eğilimi gösteren aboneleri önceden belirlemek, tahminlerin hangi faktörlerden kaynaklandığını açıklamak ve pazarlama ekiplerine "
        "önceliklendirme desteği sunmak amaçlanmıştır. Her müşteri için sonuç iki ayrık sınıftan oluştuğundan (aboneliğini sürdüren = 0, "
        "ayrılan = 1) problem gözetimli bir ikili sınıflandırma görevi olarak ele alınmıştır.",
        st["body"],
    ))

    story.append(Paragraph("2. Veri Seti, Keşifsel Bulgular ve Veri Ön İşleme", st["h1"]))
    story.append(Paragraph(
        f"Çalışmada IBM Telco Customer Churn veri seti (<i>{ds['file']}</i>; Kaggle / resmi IBM GitHub deposu) kullanılmıştır. "
        f"Bu veri seti tarihsel ve örnek bir telekomünikasyon veri seti olup, güncel bir operatörün gerçek zamanlı müşterilerini temsil "
        f"ettiği iddiası taşınmamaktadır. Veri seti {fmt_int_tr(ds['rows'])} müşteri ve hedef değişken dahil {ds['columns']} sütundan oluşmakta, "
        f"tekrarlanan satır veya kimlik içermemektedir. Toplam {fmt_int_tr(ds['churn_yes_count'])} müşteri aboneliğini sonlandırmış olup "
        f"genel müşteri kayıp oranı %{fmt_tr(ds['churn_rate_pct'], 2)} düzeyindedir (yaklaşık 2,77:1 sınıf dengesizliği).",
        st["body"],
    ))

    # Kompakt özet KPI şeridi
    kpi_data = [[
        Paragraph(f"<b>{fmt_int_tr(ds['rows'])}</b><br/>Toplam Müşteri", st["td"]),
        Paragraph(f"<b>%{fmt_tr(ds['churn_rate_pct'], 2)}</b><br/>Kayıp Oranı", st["td"]),
        Paragraph(f"<b>{fmt_int_tr(ds['train_rows'])} / {fmt_int_tr(ds['test_rows'])}</b><br/>Eğitim / Test (%80–%20)", st["td"]),
        Paragraph(f"<b>%{fmt_tr(rates['Contract']['Month-to-month']['churn_rate_pct'], 2)}</b><br/>Aydan Aya Kayıp", st["td"]),
        Paragraph(f"<b>%{fmt_tr(rates['InternetService']['Fiber optic']['churn_rate_pct'], 2)}</b><br/>Fiber Optik Kayıp", st["td"]),
    ]]
    kpi_tbl = Table(kpi_data, colWidths=[usable_w / 5.0] * 5)
    kpi_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BG_ACCENT),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(kpi_tbl)
    story.append(Spacer(1, 2.5 * mm))

    story.append(Paragraph(
        f"<b>Ön İşleme ve Veri Sızıntısı Koruması:</b> Ham veride metin (<i>object</i>) tipinde bulunan <i>TotalCharges</i> sütunundaki "
        f"<b>{ds['total_charges_blank_count']}</b> boş metin kaydının tamamı henüz ilk ayını tamamlamamış (<i>tenure = 0</i>) yeni abonelere aittir. "
        f"Veri kaybı yaşanmaması için hiçbir satır silinmemiş, sayısal dönüşüm sonrası oluşan eksik değerler <i>Pipeline</i> içinde yalnızca "
        f"eğitim katından öğrenilen medyan değerle (<i>SimpleImputer</i>) doldurulmuştur. Tekil tanımlayıcı olan <i>customerID</i> model girdilerinden "
        f"çıkarılmış, hedef değişken 0/1 kodlanmış ve veri <i>stratify=y</i> ile %80 eğitim / %20 test olarak ayrılmıştır. İlişkisel keşifsel analizler "
        f"yalnızca eğitim kümesinde yürütülmüştür. Kategorik sütunlar <i>OneHotEncoder(handle_unknown='ignore')</i> ile dönüştürülmüş, ölçek duyarlı "
        f"Lojistik Regresyon için <i>StandardScaler</i> eklenirken ağaç tabanlı modellerde orijinal ölçek korunmuştur. Alan bilgisiyle oluşturulan yedi "
        f"türetilmiş özellik 5 katlı çapraz doğrulamada F1 skorunu iyileştirmediği için (Random Forest: 0,6356 → 0,6280) nihai modelde sade 19 orijinal "
        f"özellik ile devam edilmiştir.",
        st["body"],
    ))

    story.append(Paragraph("3. Modelleme ve Değerlendirme Yaklaşımı", st["h1"]))
    story.append(Paragraph(
        "Referans performans için Dummy Classifier'ın yanı sıra Lojistik Regresyon, Karar Ağacı, Random Forest ve ek model olarak Gradient Boosting "
        "algoritmaları aynı 5 katlı <i>StratifiedKFold</i> bölümlerinde (<i>random_state=42</i>) karşılaştırılmıştır. Sınıf dengesizliği analizinde "
        "<i>class_weight='balanced'</i> kullanımının Recall değerini 24–26 puan, F1 skorunu ise 0,036–0,055 puan yükselttiği doğrulanmıştır. "
        "Aday modeller üzerinde makul boyutlu <i>GridSearchCV</i> aramaları F1 metriği hedeflenerek yalnızca eğitim kümesinde yürütülmüş; test kümesi "
        "hiperparametre veya karar eşiği seçimine dahil edilmemiştir.",
        st["body"],
    ))

    # Sayfa 1 EDA Grafikleri (yan yana 2 yüksek çözünürlüklü grafik)
    img_eda1 = scaled_image(FIGURES_DIR / "fig02_contract_churn.png", usable_w * 0.485, 58 * mm)
    img_eda2 = scaled_image(FIGURES_DIR / "fig03_tenure_churn.png", usable_w * 0.495, 58 * mm)
    eda_fig_tbl = Table([[img_eda1, img_eda2]], colWidths=[usable_w * 0.495, usable_w * 0.505])
    eda_fig_tbl.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(eda_fig_tbl)
    story.append(Paragraph(
        f"Şekil 1: Eğitim kümesinde (n=5.634) sözleşme türüne (sol) ve abonelik süresine (sağ) göre müşteri kayıp oranları. "
        f"Aydan aya sözleşmeli abonelerde kayıp %{fmt_tr(rates['Contract']['Month-to-month']['churn_rate_pct'], 2)}, "
        f"ayrılan müşterilerin medyan abonelik süresi {fmt_tr(num_eda['tenure']['yes_median'], 0)} ay (kalanlarda {fmt_tr(num_eda['tenure']['no_median'], 0)} ay) olarak gözlenmiştir.",
        st["caption"],
    ))

    story.append(Paragraph(
        f"Eğitim kümesindeki diğer belirgin örüntüler arasında elektronik çek kullananlarda %{fmt_tr(rates['PaymentMethod']['Electronic check']['churn_rate_pct'], 2)}, "
        f"çevrimiçi güvenliği olmayanlarda %{fmt_tr(rates['OnlineSecurity']['No']['churn_rate_pct'], 2)} ve teknik desteği olmayanlarda "
        f"%{fmt_tr(rates['TechSupport']['No']['churn_rate_pct'], 2)} düzeyine ulaşan yüksek kayıp oranları ile ayrılan abonelerde daha yüksek "
        f"medyan aylık ücret ({fmt_tr(num_eda['MonthlyCharges']['yes_median'], 2)} USD vs {fmt_tr(num_eda['MonthlyCharges']['no_median'], 2)} USD) "
        f"bulunmaktadır. Bu istatistiksel ilişkiler tek başına nedensellik anlamına gelmemektedir.",
        st["body"],
    ))

    # ==========================================================================
    # SAYFA 2: DENEY SONUÇLARI, DEĞERLENDİRME VE AÇIKLANABİLİRLİK
    # ==========================================================================
    story.append(PageBreak())
    story.append(Paragraph("4. Deney Sonuçları ve Model Değerlendirmesi", st["h1"]))

    # Model Karşılaştırma Tablosu (programatik)
    t_headers = [
        Paragraph("Model", st["th"]),
        Paragraph("CV F1<br/>(Ort. ± Std)", st["th"]),
        Paragraph("Test<br/>Acc.", st["th"]),
        Paragraph("Test<br/>Prec.", st["th"]),
        Paragraph("Test<br/>Recall", st["th"]),
        Paragraph("Test<br/>F1", st["th"]),
        Paragraph("Test<br/>ROC-AUC", st["th"]),
        Paragraph("Test<br/>AP", st["th"]),
        Paragraph("Test<br/>Brier", st["th"]),
        Paragraph("Süre<br/>(sn)", st["th"]),
    ]
    t_rows = [t_headers]
    for row in data["model_comparison"]:
        is_best = row["Model"] == data["selected_model"]
        st_l = st["td_left_bold"] if is_best else st["td_left"]
        st_c = st["td_bold"] if is_best else st["td"]
        name_txt = f"{row['Model']} *" if is_best else row["Model"]
        t_rows.append([
            Paragraph(name_txt, st_l),
            Paragraph(f"{fmt_tr(row['CV F1 Ort.'])} ± {fmt_tr(row['CV F1 Std.'])}", st_c),
            Paragraph(fmt_tr(row["Test Accuracy"]), st_c),
            Paragraph(fmt_tr(row["Test Precision"]), st_c),
            Paragraph(fmt_tr(row["Test Recall"]), st_c),
            Paragraph(fmt_tr(row["Test F1"]), st_c),
            Paragraph(fmt_tr(row["Test ROC-AUC"]), st_c),
            Paragraph(fmt_tr(row["Test Average Precision"]), st_c),
            Paragraph(fmt_tr(row["Test Brier Score"]), st_c),
            Paragraph(fmt_tr(row["Eğitim Süresi (sn)"], 3), st_c),
        ])

    col_w = [usable_w * x for x in [0.185, 0.145, 0.078, 0.078, 0.078, 0.078, 0.092, 0.078, 0.082, 0.106]]
    comp_tbl = Table(t_rows, colWidths=col_w)
    comp_style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ROW_ALT]),
        ("BACKGROUND", (0, 4), (-1, 4), BG_ACCENT),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]
    comp_tbl.setStyle(TableStyle(comp_style))
    story.append(comp_tbl)
    story.append(Paragraph(
        "Tablo 1: Aday modellerin 5 katlı çapraz doğrulama ve test kümesi (n=1.409) performans özeti. (* Önceden belirlenen CV F1 kriteriyle seçilen nihai model.)",
        st["caption"],
    ))

    story.append(Paragraph(
        f"<b>Nihai Model Seçimi ve Performans Yorumu:</b> Model seçimi test verisine bakılmaksızın yalnızca çapraz doğrulama F1 başarımına "
        f"dayandırılmıştır. Optimize Edilmiş Random Forest (<i>n_estimators=300, max_depth=10, min_samples_leaf=8, class_weight='balanced'</i>), "
        f"en yüksek CV F1 ortalaması ({fmt_tr(rf['CV F1 Ort.'])}) ve en düşük kat varyansı (±{fmt_tr(rf['CV F1 Std.'])}) ile nihai model seçilmiştir. "
        f"Test kümesinde de F1 = {fmt_tr(rf['Test F1'])}, Balanced Accuracy = {fmt_tr(rf['Test Balanced Acc.'])}, "
        f"ROC-AUC = {fmt_tr(rf['Test ROC-AUC'])} ve Average Precision = {fmt_tr(rf['Test Average Precision'])} elde ederek "
        f"çapraz doğrulama ile yüksek tutarlılık sergilemiştir. Model test kümesindeki 374 kayıp müşterinin {rf_cm['TP']}'ını "
        f"(%{fmt_tr(rf['Test Recall']*100, 2)} Recall) doğru yakalamış, {rf_cm['FN']} kaybı kaçırmış (FN) ve {rf_cm['FP']} yanlış alarm (FP) üretmiştir. "
        f"Referans Dummy Classifier %73,46 doğruluğa karşın sıfır kayıp tespit ederek (F1=0,0000) dengesiz veride Accuracy'nin yetersizliğini kanıtlamaktadır. "
        f"Gradient Boosting en yüksek ROC-AUC ({fmt_tr(gb['Test ROC-AUC'])}) ve en iyi olasılık kalibrasyonunu (Brier={fmt_tr(gb['Test Brier Score'])}) "
        f"sağlasa da 0,50 eşiğinde yalnızca %{fmt_tr(gb['Test Recall']*100, 1)} Recall üretmiştir. Lojistik Regresyon ise 0,092 sn eğitim süresi ve "
        f"F1={fmt_tr(lr['Test F1'])} ile hızlı, kararlı bir alternatif oluşturmuştur.",
        st["body"],
    ))

    # ROC ve PR eğrileri grafiği
    img_roc = scaled_image(FIGURES_DIR / "fig12_roc_pr_curves.png", usable_w, 60 * mm)
    story.append(Table([[img_roc]], colWidths=[usable_w], style=[("ALIGN", (0, 0), (-1, -1), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    story.append(Paragraph(
        "Şekil 2: Test kümesinde (n=1.409) aday modellerin birleşik ROC (sol) ve Precision-Recall (sağ) eğrileri.",
        st["caption"],
    ))

    story.append(Paragraph("5. Açıklanabilir Yapay Zekâ (XAI / SHAP) ve Kalibrasyon Bulguları", st["h1"]))

    img_xai = scaled_image(FIGURES_DIR / "fig14_global_xai_comparison.png", usable_w, 52 * mm)
    story.append(Table([[img_xai]], colWidths=[usable_w], style=[("ALIGN", (0, 0), (-1, -1), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    story.append(Paragraph(
        "Şekil 3: Orijinal değişken düzeyinde toplanmış Mean |SHAP| (sol), test kümesi Permutation Importance F1 (orta) ve Lojistik Regresyon yönlü katsayıları (sağ).",
        st["caption"],
    ))

    story.append(Paragraph(
        f"Dört açıklanabilirlik yöntemi (SHAP TreeExplainer, Permutation Importance, RF Gini ve Lojistik Regresyon katsayıları) birlikte incelendiğinde "
        f"müşteri kaybı tahmininde öne çıkan <b>en etkili üç faktör</b> tutarlı biçimde belirlenmiştir: "
        f"<b>(1) Sözleşme Türü (Contract):</b> Hem SHAP ({fmt_tr(top_shap[0]['mean_abs_shap'])}) hem Permutation Importance ({fmt_tr(top_perm[0]['mean_f1_drop'])}) "
        f"sıralamasında açık ara birinci sıradadır; aydan aya sözleşme riski belirgin artırırken 2 yıllık sözleşme güçlü koruyucu etki taşır. "
        f"<b>(2) İnternet Hizmeti Türü (InternetService):</b> SHAP'ta 2. ({fmt_tr(top_shap[1]['mean_abs_shap'])}), Permutation'da 3. ({fmt_tr(top_perm[2]['mean_f1_drop'])}) sıradadır; "
        f"fiber optik paketler belirgin pozitif risk katkısı üretir. "
        f"<b>(3) Abonelik Süresi (tenure) ve Güvenlik/Destek Eklentileri:</b> Permutation sıralamasında <i>tenure</i> 2. sırada ({fmt_tr(top_perm[1]['mean_f1_drop'])}), "
        f"SHAP sıralamasında ise <i>OnlineSecurity</i> ({fmt_tr(top_shap[2]['mean_abs_shap'])}) ile <i>tenure</i> ({fmt_tr(top_shap[3]['mean_abs_shap'])}) "
        f"neredeyse eşit önemle hemen ardından gelmektedir (<i>TechSupport</i>: {fmt_tr(top_shap[4]['mean_abs_shap'])}). "
        f"Olasılık kalibrasyonu incelendiğinde, <i>class_weight='balanced'</i> nedeniyle Random Forest skorlarının (Brier={fmt_tr(rf['Test Brier Score'])}) "
        f"ham gerçekleşme olasılıklarının üzerinde kaydığı görülmüştür; dolayısıyla model çıktıları mutlak olasılık yerine <b>önceliklendirme risk skoru</b> "
        f"olarak yorumlanmalıdır.",
        st["body"],
    ))

    # ==========================================================================
    # SAYFA 3: RİSK ANALİZİ, İŞ ÖNERİLERİ, SINIRLILIKLAR VE SONUÇ
    # ==========================================================================
    story.append(PageBreak())
    story.append(Paragraph("6. Karar Eşiği Optimizasyonu ve Maliyet Duyarlı Senaryo Analizi", st["h1"]))
    story.append(Paragraph(
        f"Karar eşiği test kümesine dokunulmadan yalnızca eğitim out-of-fold (OOF) tahminleri üzerinden taranmıştır. OOF F1 değerini maksimize eden "
        f"eşik {fmt_tr(thr_info['oof_optimal_threshold'], 2)} (OOF F1 = {fmt_tr(thr_info['oof_best_f1'])}) olarak belirlenmiştir. "
        f"Test kümesinde eşik 0,50'den {fmt_tr(thr_info['oof_optimal_threshold'], 2)}'ya çekildiğinde tespit edilen riskli müşteri sayısı "
        f"{thr_def['Tespit Edilen Riskli (TP)']} → {thr_opt['Tespit Edilen Riskli (TP)']} (+11 müşteri, Recall %{fmt_tr(thr_def['Recall']*100, 2)} → %{fmt_tr(thr_opt['Recall']*100, 2)}) "
        f"artmış, kaçırılan kayıp {thr_def['Kaçırılan Riskli (FN)']} → {thr_opt['Kaçırılan Riskli (FN)']}'e inmiş; buna karşılık yanlış alarm "
        f"{thr_def['Yanlış Alarm (FP)']} → {thr_opt['Yanlış Alarm (FP)']} (+29 müşteri, Precision %{fmt_tr(thr_def['Precision']*100, 2)} → %{fmt_tr(thr_opt['Precision']*100, 2)}) "
        f"yükselmiştir. Ek akademik katkı olarak <i>Total Cost = (FN × C_FN) + (FP × C_FP)</i> fonksiyonuyla dört varsayımsal maliyet oranı incelenmiştir:",
        st["body"],
    ))

    # Maliyet duyarlı senaryo tablosu
    c_headers = [
        Paragraph("Maliyet Oranı<br/>(C_FN : C_FP)", st["th"]),
        Paragraph("OOF Optimal<br/>Eşik", st["th"]),
        Paragraph("Test FN<br/>(Kaçırılan)", st["th"]),
        Paragraph("Test FP<br/>(Yanlış Alarm)", st["th"]),
        Paragraph("Test<br/>Recall", st["th"]),
        Paragraph("Test<br/>Precision", st["th"]),
        Paragraph("Varsayımsal Maliyet<br/>(Opt / 0,50)", st["th"]),
        Paragraph("Göreceli<br/>Fark", st["th"]),
    ]
    c_rows = [c_headers]
    for r in cost_scenarios:
        diff_str = f"{r['Göreceli Maliyet Farkı (%)']:+.1f}%".replace(".", ",")
        c_rows.append([
            Paragraph(r["Maliyet Oranı (C_FN : C_FP)"], st["td_bold"]),
            Paragraph(fmt_tr(r["OOF Optimal Eşik"], 2), st["td"]),
            Paragraph(str(r["Test FN (Opt)"]), st["td"]),
            Paragraph(str(r["Test FP (Opt)"]), st["td"]),
            Paragraph(fmt_tr(r["Test Recall (Opt)"]), st["td"]),
            Paragraph(fmt_tr(r["Test Precision (Opt)"]), st["td"]),
            Paragraph(f"{r['Varsayımsal Test Maliyeti (Opt)']} / {r['Varsayımsal Test Maliyeti (0,50)']}", st["td"]),
            Paragraph(diff_str, st["td_bold"]),
        ])
    c_widths = [usable_w * x for x in [0.14, 0.11, 0.105, 0.115, 0.105, 0.105, 0.21, 0.11]]
    cost_tbl = Table(c_rows, colWidths=c_widths)
    cost_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PETROL),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ROW_ALT]),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    story.append(cost_tbl)
    story.append(Paragraph(
        "Tablo 2: Varsayımsal maliyet oranı senaryoları için OOF-seçili karar eşiklerinin test kümesi sonuçları. "
        "Not: Maliyet katsayıları gerçek şirket finansalları değil, duyarlılık varsayımlarıdır; kesin kârlılık iddiası taşımaz.",
        st["caption"],
    ))

    story.append(Paragraph(
        "Dengeli ağırlıklı Random Forest, varsayılan 0,50 eşiğinde 3:1 maliyet oranına yakın bir denge sağlarken; müşteri kaybının yanlış "
        "alarmdan 5 veya 10 kat maliyetli olduğu senaryolarda eşiğin sırasıyla 0,32 ve 0,17'ye çekilmesi varsayımsal toplam maliyeti %9,1 ile %32,5 "
        "oranında düşürmektedir. GlobalTel, kampanya bütçesi ve müşteri yaşam boyu değeri tahminlerine göre uygun çalışma eşiğini seçebilir.",
        st["body"],
    ))

    # Sayfa 3: Karar eşiği ve maliyet duyarlı analiz grafikleri (yan yana kompakt)
    img_thr = scaled_image(FIGURES_DIR / "fig13_threshold_optimization.png", usable_w * 0.485, 42 * mm)
    img_cost = scaled_image(FIGURES_DIR / "fig18_cost_sensitive_analysis.png", usable_w * 0.495, 42 * mm)
    p3_fig_tbl = Table([[img_thr, img_cost]], colWidths=[usable_w * 0.495, usable_w * 0.505])
    p3_fig_tbl.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(p3_fig_tbl)
    story.append(Paragraph(
        "Şekil 4: Eğitim OOF tahminlerinde karar eşiğine göre Precision–Recall–F1 değişimi (sol) ve varsayımsal maliyet oranı eğrileri (sağ).",
        st["caption"],
    ))

    story.append(Paragraph("7. GlobalTel Yönetimine Yönelik Somut Pazarlama ve Tutundurma Önerileri", st["h1"]))
    recs = [
        "<b>1. Öncelikli Yüksek Risk Segmenti ve Sözleşme Geçiş Programı:</b> Aydan aya sözleşmeye sahip (%42,75 kayıp) ve yüksek risk skoru üreten abonelere, 1 veya 2 yıllık taahhütlere geçişi kolaylaştıran kademeli sadakat avantajları ve fiyat sabitleme teklifleri sunulmalıdır. Uzun vadeli sözleşmesi sona yaklaşan aboneler için bitişten 60–90 gün önce erken yenileme iletişimi kurgulanmalıdır.",
        "<b>2. Fiber Optik Paketlerde Değer Algısı ve Teknik Destek/Güvenlik Entegrasyonu:</b> Fiber optik abonelerinde (%42,09 kayıp) ve teknik destek (%41,75) veya çevrimiçi güvenlik (%41,94) eklentisi bulunmayan grupta kayıp oranı belirgin yüksektir. Yüksek aylık fatura ödeyen (medyan ~80 USD) fiber abonelerine sınırlı süreli ücretsiz teknik destek/güvenlik deneme paketleri ile proaktif bağlantı kalitesi kontrolü sağlanması değerlendirilmelidir.",
        "<b>3. İlk 12 Ay Erken Uyum (Onboarding) ve Otomatik Ödeme Teşviki:</b> Ayrılan müşterilerin yarısı ilk 10 ayda kaybedilmektedir. Yeni aboneler için 30., 60. ve 90. gün memnuniyet takibi ile fatura şeffaflığı iletişimi önceliklendirilmeli; elektronik çek kullanan (%45,74 kayıp) abonelere otomatik ödeme talimatına geçiş için tek seferlik indirim veya kolaylaştırılmış dijital kurulum akışları pilot olarak test edilmelidir.",
    ]
    for rec in recs:
        story.append(Paragraph(f"• {rec}", st["bullet"]))

    story.append(Paragraph("8. Araştırmanın Sınırlılıkları ve Genel Sonuç", st["h1"]))
    story.append(Paragraph(
        "<b>Sınırlılıklar:</b> (i) Veri seti tekil ve tarihsel bir örnek telekomünikasyon veri setidir; farklı pazarlara doğrudan genellenemez. "
        "(ii) Kesitsel yapı nedeniyle zaman damgası ve müşteri davranış kayması (<i>concept drift</i>) ölçümü yapılamamıştır; üretim kullanımı için "
        "zamansal (<i>out-of-time</i>) doğrulama şarttır. (iii) İstatistiksel ilişkiler nedensellik anlamına gelmez; ağ kesintisi, çağrı merkezi deneyimi "
        "ve rakip kampanyaları gibi gözlemlenmeyen etkenler veri setinde eksiktir. (iv) Kampanya dönüşüm oranları ve net finansal getiriler yalnızca "
        "kontrollü A/B deneyleriyle doğrulanabilir. (v) Dengeli sınıf ağırlıklandırması nedeniyle model skorları mutlak olasılık olarak kullanılacaksa "
        "eğitim verisi üzerinde ek olasılık kalibrasyonu (Platt/Isotonic) uygulanmalıdır.",
        st["body"],
    ))
    story.append(Paragraph(
        f"<b>Genel Sonuç:</b> Bu çalışmada veri sızıntısından arındırılmış, tekrarlanabilir ve açıklanabilir bir müşteri kaybı tahmin sistemi "
        f"geliştirilmiştir. Optimize Edilmiş Random Forest modeli test kümesinde %{fmt_tr(rf['Test Recall']*100, 2)} Recall, "
        f"{fmt_tr(rf['Test F1'])} F1-score ve {fmt_tr(rf['Test ROC-AUC'])} ROC-AUC başarımıyla ayrılma riski taşıyan müşterilerin önemli bölümünü "
        f"önceden belirleyebilmiştir. SHAP ve Permutation Importance analizleri, sözleşme türü, fiber optik internet, abonelik süresi ve "
        f"güvenlik/destek hizmetlerinin risk profilini belirleyen temel etkenler olduğunu doğrulayarak GlobalTel için veri temelli bir karar destek "
        f"altyapısı sunmuştur.",
        st["body"],
    ))

    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceBefore=3, spaceAfter=3))
    story.append(Paragraph("Kaynakça", st["h2"]))
    refs = [
        "[1] IBM Sample Data Sets. Telco Customer Churn Dataset (WA_Fn-UseC_-Telco-Customer-Churn.csv). Kaggle & IBM GitHub (IBM/telco-customer-churn-on-icp4d).",
        "[2] Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825–2830.",
        "[3] Cox, D. R. (1958). The regression analysis of binary sequences. Journal of the Royal Statistical Society: Series B, 20(2), 215–242.",
        "[4] Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5–32. / Friedman, J. H. (2001). Greedy function approximation. Annals of Statistics, 29(5), 1189–1232.",
        "[5] Lundberg, S. M., & Lee, S. I. (2017). A unified approach to interpreting model predictions (SHAP). Advances in Neural Information Processing Systems (NeurIPS), 30, 4765–4774.",
        "[6] He, H., & Garcia, E. A. (2009). Learning from imbalanced data. IEEE Trans. Knowledge and Data Engineering, 21(9), 1263–1284. / Saito, T., & Rehmsmeier, M. (2015). PLoS ONE, 10(3), e0118432.",
    ]
    for r in refs:
        story.append(Paragraph(r, st["ref"]))

    decorator = make_page_decorator(font_family)
    doc.build(story, onFirstPage=decorator, onLaterPages=decorator)
    print(f"PDF raporu başarıyla oluşturuldu: {PDF_OUTPUT}")


if __name__ == "__main__":
    generate_pdf()
