import pandas as pd
import numpy as np

# CSV dosyasını oku
df = pd.read_csv('country.csv')

print("=" * 100)
print("GÖREV 1: NÜFUSA GÖRE AZALAN SIRADA SIRALAMA")
print("=" * 100)
df_sorted = df.sort_values('Population', ascending=False)
print(df_sorted[['Country', 'Population', 'Region']].to_string(index=False))
print(f"\nToplam ülke sayısı: {len(df_sorted)}")



print("\n" + "=" * 100)
print("GÖREV 2: GDP PER CAPITA'YA GÖRE ARTAN SIRADA SIRALAMA")
print("=" * 100)
df_gdp_sorted = df.sort_values('GDP ($ per capita)', ascending=True)
print(df_gdp_sorted[['Country', 'GDP ($ per capita)', 'Region']].to_string(index=False))



print("\n" + "=" * 100)
print("GÖREV 3: NÜFUSU 10 MİLYONUN ÜZERİNDE OLAN ÜLKELER")
print("=" * 100)
df_pop_10m = df[df['Population'] > 10000000]
print(df_pop_10m[['Country', 'Population', 'Region']].to_string(index=False))
print(f"\nNüfusu 10 milyonun üzerinde olan ülke sayısı: {len(df_pop_10m)}")



print("\n" + "=" * 100)
print("GÖREV 4: EN YÜKSEK OKUR-YAZARLIK ORANINA SAHİP İLK 5 ÜLKE")
print("=" * 100)
# Literacy sütununu sayısal değere çevirdim 
df['Literacy (%)'] = pd.to_numeric(df['Literacy (%)'].astype(str).str.replace(',', '.'), errors='coerce')
df_literacy_sorted = df.sort_values('Literacy (%)', ascending=False)
top_5_literacy = df_literacy_sorted.head(5)
print(top_5_literacy[['Country', 'Literacy (%)', 'Region']].to_string(index=False))



print("\n" + "=" * 100)
print("GÖREV 5: KİŞİ BAŞI GSYİH 10.000'İN ÜZERİNDE OLAN ÜLKELER")
print("=" * 100)
df_gdp_10k = df[df['GDP ($ per capita)'] > 10000]
print(df_gdp_10k[['Country', 'GDP ($ per capita)', 'Region']].to_string(index=False))
print(f"\nGDP'si 10.000'in üzerinde olan ülke sayısı: {len(df_gdp_10k)}")



print("\n" + "=" * 100)
print("GÖREV 6: EN YÜKSEK NÜFUS YOĞUNLUĞUNA SAHİP İLK 10 ÜLKE")
print("=" * 100)
# Pop. Density sütununu sayısal değere çevir
df['Pop. Density (per sq. mi.)'] = pd.to_numeric(df['Pop. Density (per sq. mi.)'].astype(str).str.replace(',', '.'), errors='coerce')
df_density_sorted = df.sort_values('Pop. Density (per sq. mi.)', ascending=False)
top_10_density = df_density_sorted.head(10)
print(top_10_density[['Country', 'Pop. Density (per sq. mi.)', 'Region']].to_string(index=False))