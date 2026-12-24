# Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini ve Açıklanabilir Risk Analizi

**Customer Churn Prediction and Explainable Risk Analysis in the Telecommunications Sector Using Machine Learning Methods**

- **Ders:** Python ile Makine Öğrenmesi — Proje 1
- **Öğrenciler:** Mehmet Mert Kutlukaya ve Beşir Adil Araboğa
- **Öğrenme Türü:** Gözetimli Öğrenme — İkili Sınıflandırma (`Churn`: `No = 0`, `Yes = 1`)
- **Zorunlu Teslim Dosyaları:** `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb` ve `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf`

## Veri Seti ve Kaynak

- **Dosya:** `data/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- **Boyut:** 7.043 müşteri × 21 sütun (tekrarlanan kayıt veya müşteri kimliği yok; genel kayıp oranı %26,54)
- **Kaynak:** IBM Telco Customer Churn ([Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) / [IBM Resmi GitHub Deposu](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv))
- **Not:** Veri seti tarihsel ve örnek (sample) bir telekomünikasyon veri setidir; güncel bir operatörün gerçek zamanlı abonelerini temsil etmemektedir.

## Klasör Yapısı

```text
telecom-churn-project/
├── mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb   # Baştan sona çalıştırılmış, çıktıları kayıtlı Jupyter Notebook
├── mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf     # 3 sayfalık akademik PDF rapor
├── README.md
├── requirements.txt
├── data/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── figures/                         # Yüksek çözünürlüklü (300 DPI) analiz ve model grafikleri (19 adet)
├── results/
│   ├── model_comparison.csv
│   ├── evaluation_metrics.json
│   └── threshold_analysis.csv
├── scripts/
│   └── generate_report.py           # JSON/CSV çıktılarından PDF raporunu programatik üretir
└── validation/
    └── validation_report.md         # Rubrik uyumluluk ve teknik doğrulama raporu
```

## Tekrarlanabilir Çalıştırma Talimatları

1. Bağımlılıkları kurun:
   ```bash
   pip install -r requirements.txt
   ```
2. Notebook'u temiz bir çekirdek üzerinde baştan sona çalıştırın:
   ```bash
   python -c "import nbformat; from nbclient import NotebookClient; f='mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb'; nb=nbformat.read(f, 4); NotebookClient(nb, timeout=300, kernel_name='python3').execute(); nbformat.write(nb, f)"
   ```
3. Deney sonuçlarından PDF raporunu yeniden üretin:
   ```bash
   python scripts/generate_report.py
   ```

## Temel Deney Sonuçları (Test Kümesi, n = 1.409)

| Model | CV F1 (Ort. ± Std) | Test Accuracy | Test Precision | Test Recall | Test F1 | Test ROC-AUC | Test AP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dummy Classifier | 0,0000 ± 0,0000 | 0,7346 | 0,0000 | 0,0000 | 0,0000 | 0,5000 | 0,2654 |
| Logistic Regression | 0,6289 ± 0,0213 | 0,7417 | 0,5087 | 0,7861 | 0,6176 | 0,8407 | 0,6329 |
| Decision Tree | 0,6194 ± 0,0182 | 0,7459 | 0,5140 | 0,7834 | 0,6208 | 0,8144 | 0,5477 |
| **Random Forest (Seçilen)** | **0,6343 ± 0,0121** | **0,7630** | **0,5370** | **0,7754** | **0,6346** | **0,8443** | **0,6554** |
| Gradient Boosting | 0,5912 ± 0,0217 | 0,8070 | 0,6783 | 0,5187 | 0,5879 | 0,8467 | 0,6657 |
