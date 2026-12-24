# Doğrulama ve Rubrik Uyumluluk Raporu

**Proje:** Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini ve Açıklanabilir Risk Analizi  
**Öğrenciler:** Mehmet Mert Kutlukaya ve Beşir Adil Araboğa  
**Teslim Dosyaları:** `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb`, `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf`  
**Not:** Bu rapor öğretim üyesi yerine not vermez; yalnızca her değerlendirme kriterinin somut dosya ve Notebook bölümleriyle karşılanma durumunu belgeler.

---

## 1. Akademik Değerlendirme Rubriği Uyumluluk Tablosu

| Değerlendirme kriteri | Maksimum puan | Tamamlanma durumu | Kanıt / Notebook bölümü |
|---|---:|---|---|
| Problem tanımı ve EDA | 15 | Tamamlandı | **Bölüm 1 (1.1–1.4):** Problem tanımı, 6 araştırma sorusu, veri kaynağı doğrulaması (7.043×21, %26,54 churn), 21 değişkenlik veri sözlüğü, eğitim kümesi üzerinde Ki-kare/Mann-Whitney U testleri ve 9 yüksek çözünürlüklü EDA grafiği (`fig01`–`fig09`) ile akademik yorumlar. |
| Veri ön işleme | 20 | Tamamlandı | **Bölüm 2 (2.1–2.5):** `TotalCharges` 11 boş metin kaydının (`tenure == 0`) analizi ve veri kaybı olmadan `Pipeline` içinde `SimpleImputer` ile işlenmesi, `customerID` çıkarımı, `Churn` 0/1 kodlaması, %80/%20 katmanlı ayrım (`random_state=42`), `ColumnTransformer` + `OneHotEncoder(handle_unknown="ignore")` + `StandardScaler`, 7 türetilmiş özellik için 5 katlı CV testi ve `class_weight=None` vs `balanced` dengesizlik analizi. |
| Model geliştirme | 25 | Tamamlandı | **Bölüm 3 (3.1–3.4):** Dummy Classifier referans modeli + 4 gerçek sınıflandırıcı (Lojistik Regresyon — sigmoid denklemiyle, Karar Ağacı, Random Forest, Gradient Boosting), aynı 5 katlı `StratifiedKFold` bölümlerinde varsayılan değerlendirme, `GridSearchCV` (F1 hedefi) ile hiperparametre optimizasyonu, eğitim–doğrulama aşırı öğrenme kontrolü ve test verisine bakılmadan CV F1 kriteriyle nihai model seçimi. |
| Model değerlendirme | 20 | Tamamlandı | **Bölüm 4 (4.1–4.6):** LaTeX metrik formülleri, kullanılmamış test kümesinde (`n=1.409`) 8+ metrikli birleşik tablo (`results/model_comparison.csv`), performans grafikleri (`fig10`–`fig12`), OOF tabanlı karar eşiği optimizasyonu (`0,10–0,90`, `t=0,46`, `fig13`, `results/threshold_analysis.csv`), küresel XAI (SHAP, Permutation Importance, RF Gini, LR katsayıları — `fig14`–`fig15`), olasılık kalibrasyonu (`Brier=0,1563`, `fig16`) ve 3 anonim bireysel risk analizi + SHAP Waterfall (`fig17`). |
| Kod kalitesi | 10 | Tamamlandı | PEP 8 uyumlu isimlendirme, Türkçe açıklamalar, `pathlib` ile platformdan bağımsız yollar, `random_state=42`, kütüphane sürüm kaydı, temiz çekirdekte `nbclient` ile 30/30 kod hücresinin sıfır hatayla çalıştırılması (107,2 sn) ve tüm çıktıların kaydedilmesi. |
| Sonuç raporu ve iş önerisi | 10 | Tamamlandı | **Bölüm 5 (5.1–5.4)** ve **`mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf` (3 sayfa):** GlobalTel için veriye dayalı pazarlama önerileri, varsayımsal maliyet duyarlı karar analizi (`1:1`, `3:1`, `5:1`, `10:1`, `fig18`), sınırlılıklar, gelecek çalışmalar, doğrulanmış kaynakça ve `evaluation_metrics.json` ile %100 birebir eşleşen, görsel olarak doğrulanmış 3 sayfalık A4 PDF rapor. |

---

## 2. Kabul Kriterleri Doğrulama Listesi

### Veri Doğrulama
- [x] Orijinal IBM Telco Customer Churn veri seti (`WA_Fn-UseC_-Telco-Customer-Churn.csv`) kullanıldı (IBM resmi GitHub deposu, Kaggle sürümü ile birebir aynı).
- [x] Veri setinin boyutu (7.043 satır × 21 sütun) ve sütun yapısı doğrulandı.
- [x] `TotalCharges` sütunundaki 11 boş metin kaydı (`tenure == 0`) tespit edildi, `pd.to_numeric(..., errors="coerce")` ile dönüştürüldü ve veri kaybı olmadan `Pipeline` içindeki `SimpleImputer` ile işlendi.
- [x] Eksik ve tekrarlanan kayıtlar (`0` tekrarlanan satır, `0` tekrarlanan `customerID`) incelendi.
- [x] Hedef değişken `No = 0`, `Yes = 1` biçiminde tutarlı kodlandı.
- [x] `customerID` model girdilerinden çıkarıldı.
- [x] Veri sızıntısı bulunmadığı kontrol edildi (ilişkisel EDA, ön işleme parametreleri, CV, hiperparametre optimizasyonu ve eşik seçimi yalnızca eğitim kümesi/katları üzerinde yürütüldü).

### Model Doğrulama
- [x] Dört gerçek sınıflandırma algoritması (Lojistik Regresyon, Karar Ağacı, Random Forest, Gradient Boosting) eğitildi ve karşılaştırıldı.
- [x] Dummy Classifier referans modeli oluşturuldu (`Test Acc = 0,7346`, `Test F1 = 0,0000`).
- [x] Katmanlı %80 / %20 (`stratify=y`, `random_state=42`) eğitim/test ayrımı uygulandı (her iki kümede kayıp oranı %26,54).
- [x] Tüm modeller aynı 5 katlı `StratifiedKFold` bölümlerinde değerlendirildi.
- [x] Sınıf dengesizliği (`class_weight=None` vs `balanced`) deneysel olarak incelendi.
- [x] Accuracy, Precision, Recall, F1-score, Specificity, Balanced Accuracy, ROC-AUC, Average Precision ve Brier Score hesaplandı.
- [x] Beş modelin tamamı için Confusion Matrix oluşturuldu (`fig11_confusion_matrices.png`).
- [x] Birleşik ROC ve Precision-Recall analizi gerçekleştirildi (`fig12_roc_pr_curves.png`).
- [x] Nihai modelin (Optimize Edilmiş Random Forest) seçilme gerekçesi önceden belirlenen CV F1 kriterine dayandırıldı.
- [x] Test verisi hiperparametre veya karar eşiği seçiminde kullanılmadı.

### Akademik Doğrulama
- [x] Beş zorunlu Notebook ana bölümü mevcut ve korunmuştur.
- [x] Bütün grafikler (19 adet, 300 DPI) Türkçe başlık, eksen etiketi ve yorumlarla sunulmuştur.
- [x] Tüm kod blokları Markdown ve/veya Türkçe yorum satırlarıyla açıklanmıştır.
- [x] Müşteri kaybıyla ilişkili en önemli üç faktör (`Contract`, `InternetService`, `tenure` — yanında `OnlineSecurity`/`TechSupport`) deneysel olarak belirlendi.
- [x] GlobalTel pazarlama ekibine yönelik veriye dayalı, nedensellik abartısından uzak somut öneriler oluşturuldu.
- [x] Bulgular, katkı sağlamayan özellik mühendisliği deneyi ve tüm çalışma sınırlılıkları şeffaf biçimde açıklandı.
- [x] Varsayımsal ekonomik maliyet senaryoları gerçek deney sonuçlarından açıkça ayrıldı.
- [x] Kaynakçadaki tüm yayınlar gerçek ve doğrulanmıştır.
- [x] Hiçbir metrik, grafik veya bulgu uydurulmadı; tüm çıktılar çalıştırılmış koddan üretildi.

### Teknik Doğrulama
- [x] `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb` geçerli `.ipynb` (v4) formatındadır.
- [x] Notebook temiz bir çekirdek üzerinde `nbclient` ile ilk hücreden son hücreye (63 hücre: 30 kod + 33 Markdown) başarıyla çalıştırıldı.
- [x] Hata içeren kod hücresi bulunmamaktadır (`0 / 30` hata).
- [x] Tüm Notebook çıktıları ve görseller dosyaya kaydedildi.
- [x] `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf` başarıyla açılıyor ve tam **3 sayfa** uzunluğundadır (≤ 3 sayfa kuralı sağlandı).
- [x] PDF `pymupdf` ile 180 DPI sayfa görüntülerine dönüştürülerek 3 sayfanın tamamı görsel olarak incelendi; Türkçe karakterler (`ç, ğ, ı, İ, ö, ş, ü`), tablolar ve grafikler taşma veya kesilme olmadan doğrulandı.
- [x] PDF metrikleri `results/evaluation_metrics.json` üzerinden programatik olarak aktarıldığı için Notebook çıktılarıyla birebir eşleşmektedir.
- [x] Dosya adları teslim kurallarına uygundur (`mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.ipynb`, `mehmet_mert_kutlukaya_besir_adil_araboga_bitirme_projesi.pdf`).

---

## 3. Tespit Edilen ve Çözülemeyen Sorunlar

- **Çözülemeyen kritik sorun:** Bulunmamaktadır.
- **Not (Veri Erişimi):** Kaggle doğrudan kimlik doğrulaması gerektirdiği için orijinal `WA_Fn-UseC_-Telco-Customer-Churn.csv` dosyası IBM'in resmi GitHub deposundan (`IBM/telco-customer-churn-on-icp4d`) temin edilmiş, 7.043 satır ve 21 sütunluk tam eşleşme doğrulanmıştır.
- **Not (Olasılık Kalibrasyonu):** `class_weight="balanced"` nedeniyle nihai Random Forest çıktılarında kalibrasyon kayması (`Brier = 0,1563`) gözlenmiş ve hem Notebook'ta hem PDF raporda çıktıların ham olasılık yerine önceliklendirme risk skoru olarak kullanılması gerektiği açıkça belirtilmiştir.
