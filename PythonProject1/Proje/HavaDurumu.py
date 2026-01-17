import streamlit as st
import sqlite3
import pandas as pd

baglan = sqlite3.connect("havadurumu.db")
imlec = baglan.cursor()

imlec.execute("""
CREATE TABLE IF NOT EXISTS Hava (
    id INTEGER PRIMARY KEY,
    sehir TEXT,
    tarih TEXT,
    sicaklik REAL
)
""")

sehirler = [
    "Adana","Adıyaman","Afyonkarahisar","Ağrı","Aksaray","Amasya","Ankara","Antalya","Ardahan","Artvin",
    "Aydın","Balıkesir","Bartın","Batman","Bayburt","Bilecik","Bingöl","Bitlis","Bolu","Burdur",
    "Bursa","Çanakkale","Çankırı","Çorum","Denizli","Diyarbakır","Düzce","Edirne","Elazığ","Erzincan",
    "Erzurum","Eskişehir","Gaziantep","Giresun","Gümüşhane","Hakkari","Hatay","Iğdır","Isparta","İstanbul",
    "İzmir","Kahramanmaraş","Karabük","Karaman","Kars","Kastamonu","Kayseri","Kırıkkale","Kırklareli","Kırşehir",
    "Kilis","Kocaeli","Konya","Kütahya","Malatya","Manisa","Mardin","Mersin","Muğla","Muş",
    "Nevşehir","Niğde","Ordu","Osmaniye","Rize","Sakarya","Samsun","Siirt","Sinop","Sivas",
    "Şanlıurfa","Şırnak","Tekirdağ","Tokat","Trabzon","Tunceli","Uşak","Van","Yalova","Yozgat","Zonguldak"
]

def ekle(sehir, tarih, sicaklik):
    sql_cumlesi = """
    INSERT INTO Hava (id, sehir, tarih, sicaklik)
        VALUES (?, ?, ?, ?)
    """
    parametreler = [None, sehir, str(tarih), sicaklik]
    imlec.execute(sql_cumlesi, parametreler)
    baglan.commit()

def getir(sehir,tarih):
    sql_cumlesi = """SELECT tarih, sicaklik FROM Hava WHERE sehir = ? AND tarih = ?"""
    df = pd.read_sql_query(
        sql_cumlesi,baglan,params=[sehir, str(tarih)]
    )
    return df


st.title("Hava Durumu Analizi!")
Sehir = st.selectbox("Şehir", sehirler)
Tarih = st.date_input("Tarih")
sicaklik = st.number_input("Sicaklik")
dugme = st.button("Kaydet")
if dugme:
    ekle(Sehir, Tarih, sicaklik)

secilen_sehir = st.selectbox("Seçilen Şehir", sehirler)
secilen_tarih = st.date_input("Seçilen Tarih")
if secilen_sehir:
    df = getir(secilen_sehir,secilen_tarih)
    st.dataframe(df)

    if df.empty is False:
        ortalama = df["sicaklik"].mean()
        st.success(f"{secilen_sehir} şehri için ortalama sıcaklık: **{ortalama} °C**")
    else:
        st.warning("Bu şehir için veri yok!")

baglan.commit()

baglan.close()
