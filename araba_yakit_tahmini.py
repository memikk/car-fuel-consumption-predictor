import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Elimizdeki araç verileri
arac_verileri = {
    'Motor_Hacmi': [1.0, 1.2, 1.4, 1.5, 1.6, 2.0, 2.4, 3.0, 3.5, 4.0],
    'Tuketim_Miktari': [5.2, 5.8, 6.4, 6.8, 7.2, 8.5, 9.8, 11.5, 13.0, 14.5]
}

# Verileri tablo haline getir
veri_tablosu = pd.DataFrame(arac_verileri)

print("--- Mevcut Araç Listesi ---")
print(veri_tablosu)
print("\n")

# Hesaplama için ayır
hacimler = veri_tablosu[['Motor_Hacmi']]
tuketimler = veri_tablosu['Tuketim_Miktari']

# Regresyon modelini kur ve veriyi işle
hesaplayici = LinearRegression()
hesaplayici.fit(hacimler, tuketimler)

print("Analiz tamamlandı.")
print("-" * 30)

try:
    print("\nHesaplanacak motor hacmini girin (Örn: 1.8):")
    girilen_hacim = float(input("Motor Hacmi: "))
    
    # Sonucu hesapla
    tahmini_sonuc = hesaplayici.predict([[girilen_hacim]])[0]
    
    print(f"\n>>> {girilen_hacim}L motor için öngörülen tüketim: {tahmini_sonuc:.2f} L/100km")
    
    # Grafik oluştur
    plt.scatter(veri_tablosu['Motor_Hacmi'], veri_tablosu['Tuketim_Miktari'], color='blue', label='Kayıtlı Araçlar')
    plt.plot(veri_tablosu['Motor_Hacmi'], hesaplayici.predict(hacimler), color='red', label='Ortalama Eğrisi')
    
    # Kullanıcının tahminini grafiğe ekle (Yeşil Nokta)
    plt.scatter(girilen_hacim, tahmini_sonuc, color='green', s=100, label='Tahmin Edilen Araç')

    plt.title('Motor Hacmi ve Tüketim Analizi')
    plt.xlabel('Motor (L)')
    plt.ylabel('Tüketim (L/100km)')
    plt.legend()
    plt.grid(True)
    plt.show()

except ValueError:
    print("Hata: Lütfen geçerli bir sayı girin.")
