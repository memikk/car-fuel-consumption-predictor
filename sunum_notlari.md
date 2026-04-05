# Sunum Notları: Araç Yakıt Tüketimi Tahmini

## 1. Projenin Amacı
Bu projede, araçların motor büyüklüğüne bakarak ortalama ne kadar yakıt tükettiğini tahmin etmeye çalıştım. Amacım, elimizdeki geçmiş verilere dayanarak, yeni bir araç için mantıklı bir tahmin yapabilen basit bir yazılım geliştirmekti.

## 2. Kullanılan Veriler
Projemde küçük ve anlaşılır bir veri seti kullandım. Örneğin 1.2, 1.6 ve 2.0 litre gibi farklı motor hacimlerine sahip araçların ortalama yakıt tüketimlerini (litre/100km) listeledim. Bu veriler programın öğrenmesi için temel oluşturdu.

## 3. Kullanılan Yöntem
Tahmin sistemini kurmak için "Doğrusal Regresyon" (Linear Regression) adı verilen temel bir yöntem kullandım. Bu yöntem, motor hacmi arttıkça yakıt tüketiminin de belli bir oranda arttığını varsayıyor ve verilerin ortasından geçen en uygun doğruyu buluyor.

## 4. Programın Çalışma Mantığı
Program çalıştırıldığında önce elimizdeki araç verilerini okuyor ve motor hacmi ile yakıt arasındaki ilişkiyi analiz ediyor. Daha sonra bizden tahmin etmek istediğimiz aracın motor hacmini girmemizi istiyor ve hesaplamayı yapıyor.

## 5. Grafik ve Tahmin
Sonuçları görselleştirmek için bir grafik çizdirdim. Grafikteki **mavi noktalar** gerçek araç verilerini, **kırmızı çizgi** ise programın bulduğu genel ortalamayı gösteriyor. Kendi yaptığımız tahmin ise grafikte **yeşil ve büyük bir nokta** olarak beliriyor, böylece nerede durduğunu net görebiliyoruz.

## 6. Sonuç
Bu proje sayesinde veri kullanarak nasıl geleceğe yönelik basit tahminler yapılabileceğini gördüm. Küçük bir matematiksel model ve Python ile motor hacmine bakarak gerçekçi yakıt tüketim değerleri elde edebiliyoruz.
