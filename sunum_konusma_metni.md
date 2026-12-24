# Sunum Konuşma Metni (Slayt Slayt)

**Proje:** Makine Öğrenmesi Yöntemleri ile Telekomünikasyon Sektöründe Müşteri Kaybı Tahmini ve Açıklanabilir Risk Analizi  
**Sunanlar:** Mehmet Mert Kutlukaya ve Beşir Adil Araboğa  
**Önerilen Süre:** 8–10 dakika (Slayt başına ~40–50 saniye)  
**Önerilen Paylaşım:** Slayt 1–6 (1. Konuşmacı) | Slayt 7–12 (2. Konuşmacı)

> **PowerPoint'te Nerede Görünür?**  
> `mehmet_mert_kutlukaya_besir_adil_araboga_sunum.pptx` dosyasını PowerPoint'te açtığınızda:
> - Düzenleme ekranında en alttaki **"Notlar" (Notes)** butonuna tıklayarak her slaytın konuşma metnini görebilirsiniz.
> - Sunum yaparken **Slayt Gösterisi → Sunucu Görünümü (Presenter View)** açtığınızda projeksiyonda sadece slayt görünür, kendi bilgisayar ekranınızda ise slaytın yanında bu konuşma metinleri görünür.

---

## Slayt 1 — Kapak
> "Merhaba hocam ve arkadaşlar. Ben [Mehmet Mert Kutlukaya / Beşir Adil Araboğa], proje ortağım [diğer isim] ile birlikte 'Python ile Makine Öğrenmesi' dersi kapsamında hazırladığımız telekomünikasyon sektöründe müşteri kaybı (churn) tahmini ve açıklanabilir risk analizi projemizi sunacağız."

## Slayt 2 — Problem Tanımı ve Araştırma Soruları
> "Kurgusal GlobalTel senaryosunda amacımız, aboneliğini sonlandırma riski taşıyan müşterileri önceden tespit ederek pazarlama ekibine veri temelli önceliklendirme desteği sunmaktır. Hedef değişkenimiz olan `Churn` iki değer aldığı için (`No = 0`, `Yes = 1`) bu bir gözetimli ikili sınıflandırma problemidir. Sunum boyunca sağdaki altı araştırma sorusuna — en etkili faktörlerden sınıf dengesizliğine, model başarımından açıklanabilirliğe kadar — veriye dayalı yanıtlar vereceğiz."

## Slayt 3 — Veri Seti ve Hedef Değişken Dağılımı
> "Çalışmada orijinal IBM Telco Customer Churn veri setini kullandık. Veri setimiz 7.043 müşteri ve 21 sütundan oluşuyor; tekrarlanan kayıt veya müşteri kimliği yok. Ancak iki kritik nokta tespit ettik: Birincisi, abonelerin %26,54'ü ayrılmış durumda — yani yaklaşık 2,77'ye 1 oranında sınıf dengesizliği var ve bu yüzden yalnızca Accuracy metriğine bakmak yanıltıcı olur. İkincisi, `TotalCharges` sütunu ham veride metin tipindeydi ve 11 kayıtta boşluk karakteri vardı; bunların tamamı henüz 0 aylık yeni aboneler olduğu için hiçbir satırı silmedik. Ayrıca veri sızıntısını önlemek için tüm ilişkisel keşifsel analizleri yalnızca %80 eğitim kümesi üzerinde yaptık."

## Slayt 4 — Keşifsel Analiz: Sözleşme Türü ve Abonelik Süresi
> "Eğitim kümesindeki en çarpıcı iki bulgu sözleşme türü ve abonelik süresinde ortaya çıktı. Sol grafikte gördüğünüz gibi aydan aya sözleşmeli abonelerin %42,75'i ayrılırken, 1 yıllık sözleşmelerde bu oran %11,08'e, 2 yıllık sözleşmelerde ise yalnızca %2,87'ye düşüyor. Sağ grafikte ise ayrılan müşterilerin yarısının ilk 10 ay içinde şirketten koptuğunu, ilk 6 ayda kayıp oranının %50'nin üzerine çıktığını görüyoruz."

## Slayt 5 — Keşifsel Analiz: Hizmetler, Ödeme ve Aylık Ücretler
> "Hizmet ve ödeme tarafında dört net örüntü öne çıkıyor: Elektronik çek kullanan abonelerde kayıp oranı %45,74 iken otomatik ödemelerde %15–16 bandına iniyor. Fiber optik abonelerinde kayıp %42,09 ile DSL'in iki katından fazla. Teknik destek veya çevrimiçi güvenlik almayan internet abonelerinde kayıp %41'in üzerinde iken, bu hizmetleri alanlarda %14–15 seviyesinde kalıyor. Ayrıca ayrılan müşterilerin medyan aylık faturası yaklaşık 80 dolar, kalanların ise 64 dolar. Elbette bunların istatistiksel ilişki olduğunu, tek başına nedensellik kanıtlamadığını özellikle belirtiyoruz."

## Slayt 6 — Veri Ön İşleme, Özellik Mühendisliği ve Sınıf Dengesizliği
> "Veri sızıntısını tamamen engellemek için eksik veri doldurma (`SimpleImputer`), `OneHotEncoder(handle_unknown='ignore')` ve Lojistik Regresyon için `StandardScaler` adımlarının tamamını scikit-learn `Pipeline` ve `ColumnTransformer` içine gömdük. Alan bilgisiyle 7 yeni özellik ürettik ama 5 katlı çapraz doğrulamada F1 skorunu iyileştirmedikleri için (örneğin Random Forest'ta 0,6356'dan 0,6280'e düştü) bilimsel yalınlık gereği bunları modele eklemedik. Sınıf dengesizliğinde ise `class_weight='balanced'` kullanımının Recall'u 24–26 puan, F1 skorunu ise 0,036–0,055 puan artırdığını doğruladık; test verisine hiçbir örnekleme uygulamadık."

---
*(İsterseniz bu noktada 2. konuşmacı devralabilir.)*

## Slayt 7 — Model Geliştirme ve Karşılaştırma Tablosu
> "Referans performans için Dummy Classifier'ın yanında Lojistik Regresyon, Karar Ağacı, Random Forest ve ek model olarak Gradient Boosting algoritmalarını aynı 5 katlı `StratifiedKFold` bölümlerinde karşılaştırdık ve `GridSearchCV` ile F1 metriğini optimize ettik. Model seçimini test kümesine bakmadan yalnızca çapraz doğrulama F1 başarımına dayandırdık. Optimize edilmiş Random Forest, 0,6343 CV F1 ortalaması ve en düşük standart sapmayla (±0,0121) birinci oldu; test kümesinde de 0,6346 F1 elde ederek yüksek genelleme tutarlılığı gösterdi. Dummy Classifier ise %73,46 doğruluk üretmesine rağmen tek bir kaybı bile yakalayamadı (`F1 = 0`)."

## Slayt 8 — Test Kümesi Performansı ve Hata Analizi
> "ROC ve Precision-Recall eğrilerinde modellerimizin referans çizgisinin çok üzerinde ayırt edicilik sunduğunu görüyoruz. Nihai Random Forest modelimiz test kümesinde 0,8443 ROC-AUC ve temel oran 0,265'in yaklaşık 2,5 katı olan 0,6554 Average Precision değerine ulaştı. Alttaki karmaşıklık matrisi özetine baktığımızda, test kümesindeki 374 ayrılan müşterinin 290'ını (%77,54 Recall) doğru tespit ettiğimizi, 84 müşteriyi kaçırdığımızı ve 250 yanlış alarm ürettiğimizi görüyoruz."

## Slayt 9 — Açıklanabilir Yapay Zekâ (XAI / SHAP)
> "Modelimizin neden bu kararları verdiğini açıklamak için SHAP `TreeExplainer`, Permutation Importance, Random Forest Gini ve Lojistik Regresyon yönlü katsayılarını birlikte inceledik. Dört yöntemin tamamı tutarlı biçimde en etkili üç faktörü işaret ediyor: Birinci sırada sözleşme türü (`Contract`), ikinci sırada internet hizmeti türü (`InternetService` — özellikle fiber optik), üçüncü sırada ise abonelik süresi (`tenure`) ile çevrimiçi güvenlik (`OnlineSecurity`) ve teknik destek (`TechSupport`) eklentileri."

## Slayt 10 — Bireysel Müşteri Risk Analizi ve Kalibrasyon
> "Sol tarafta test kümesinden yüksek riskli anonim bir müşteri için SHAP Waterfall grafiğini görüyoruz. Taban değer 0,499'dan başlayarak aydan aya sözleşme, fiber optik internet, elektronik çek ve güvenlik/destek eksikliği pozitif katkılar ekleyip risk skorunu 0,849'a taşıyor. Sağ altta ise önemli bir bilimsel dürüstlük notumuz var: `class_weight='balanced'` kullandığımız için Random Forest'ın Brier skoru 0,1563'te kaldı ve ham skorlar gerçek olasılığın üzerinde kayıyor. Dolayısıyla bu çıktıları kesin olasılık yerine önceliklendirme risk skoru olarak yorumluyoruz."

## Slayt 11 — Karar Eşiği ve Maliyet Duyarlı Senaryo Analizi
> "Karar eşiğini test verisine dokunmadan yalnızca eğitim out-of-fold tahminleri üzerinden taradık. F1 için optimal eşik 0,46 çıktı; bu eşik test kümesinde yakalanan riskli müşteri sayısını 290'dan 301'e (Recall %80,5) çıkarırken 29 ek yanlış alarm getirdi. Ek akademik katkı olarak `Total Cost = (FN × C_FN) + (FP × C_FP)` formülüyle dört varsayımsal maliyet oranı inceledik. Müşteri kaybının yanlış alarmdan 5 veya 10 kat maliyetli olduğu senaryolarda eşiği aşağı çekmek varsayımsal toplam maliyeti %9,1 ile %32,5 arasında düşürüyor. Bu değerlerin gerçek şirket finansalı değil senaryo varsayımı olduğunu özellikle vurguluyoruz."

## Slayt 12 — İş Önerileri, Sınırlılıklar ve Kapanış
> "Sonuç olarak GlobalTel yönetimine veriye dayalı üç somut öneri sunuyoruz: Birincisi, aydan aya yüksek riskli aboneler için 1–2 yıllık sözleşmeye geçiş teşvikleri. İkincisi, yüksek faturalı fiber optik abonelerine ücretsiz teknik destek ve güvenlik deneme paketleri. Üçüncüsü, ilk 12 ay erken uyum takibi ve elektronik çek kullanıcılarına otomatik ödeme teşviki. Çalışmamızın temel sınırlılıkları tarihsel ve kesitsel bir örnek veri seti kullanmamız, zamansal davranış kaymasını ölçemememiz ve önerilerin gerçek etkisinin mutlaka kontrollü A/B testleriyle doğrulanması gerekliliğidir. Dinlediğiniz için teşekkür ederiz, sorularınız varsa memnuniyetle yanıtlayabiliriz."
