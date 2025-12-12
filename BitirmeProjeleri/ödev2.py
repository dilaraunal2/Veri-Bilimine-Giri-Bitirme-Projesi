import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv('50_Startups.csv')

print("Veri Seti İlk 5 Satır:")
print(data.head())
print("\n" + "="*80 + "\n")

# Figure boyutunu ayarlama
plt.rcParams['figure.figsize'] = (15, 10)

# GÖREV 1: R&D Harcaması ve Kâr Arasındaki İlişki (Scatter Plot): Ar-Ge harcamaları ile kâr arasındaki ilişkiyi gösteren bir dağılım grafiği.
plt.subplot(2, 2, 1)
plt.scatter(data['R&D Spend'], data['Profit'], alpha=0.6, color='blue', edgecolors='black')
plt.xlabel('R&D Harcaması ($)', fontsize=10)
plt.ylabel('Kâr ($)', fontsize=10)
plt.title('R&D Harcaması ve Kâr Arasındaki İlişki', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)

# GÖREV 2: Yönetim Harcamaları ve Kâr Arasındaki İlişki (Scatter Plot): Yönetim harcamaları ile kâr arasındaki ilişkiyi gösteren bir dağılım grafiği.
plt.subplot(2, 2, 2)
plt.scatter(data['Administration'], data['Profit'], alpha=0.6, color='green', edgecolors='black')
plt.xlabel('Yönetim Harcaması ($)', fontsize=10)
plt.ylabel('Kâr ($)', fontsize=10)
plt.title('Yönetim Harcamaları ve Kâr Arasındaki İlişki', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3)

# GÖREV 3:  Eyaletlere Göre Ortalama Kâr (Bar Chart): Farklı eyaletlerdeki startup'ların ortalama kârlarını karşılaştıran bir çubuk grafik.
plt.subplot(2, 2, 3)
avg_profit_by_state = data.groupby('State')['Profit'].mean().sort_values(ascending=False)
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
plt.bar(avg_profit_by_state.index, avg_profit_by_state.values, color=colors, edgecolor='black')
plt.xlabel('Eyalet', fontsize=10)
plt.ylabel('Ortalama Kâr ($)', fontsize=10)
plt.title('Eyaletlere Göre Ortalama Kâr', fontsize=12, fontweight='bold')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3, axis='y')

# Değerleri çubukların üzerine yazma
for i, (state, value) in enumerate(avg_profit_by_state.items()):
    plt.text(i, value, f'${value:,.0f}', ha='center', va='bottom', fontsize=9)

# GÖREV 4: Harcama Türlerinin Karşılaştırması (Boxplot): R&D, yönetim ve pazarlama harcamalarının dağılımını karşılaştıran bir kutu grafiği.
plt.subplot(2, 2, 4)
spending_data = [data['R&D Spend'], data['Administration'], data['Marketing Spend']]
box = plt.boxplot(spending_data, labels=['R&D', 'Yönetim', 'Pazarlama'], 
                  patch_artist=True, notch=True)

# Renklendirme
colors_box = ['lightblue', 'lightgreen', 'lightcoral']
for patch, color in zip(box['boxes'], colors_box):
    patch.set_facecolor(color)

plt.ylabel('Harcama Miktarı ($)', fontsize=10)
plt.title('Harcama Türlerinin Karşılaştırması', fontsize=12, fontweight='bold')
plt.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# İstatistiksel Özet
print("\n" + "="*80)
print("İSTATİSTİKSEL ÖZET")
print("="*80)
print("\nEyaletlere Göre Ortalama Kâr:")
print(avg_profit_by_state)
print("\n\nHarcama Türlerinin İstatistikleri:")
print(data[['R&D Spend', 'Administration', 'Marketing Spend', 'Profit']].describe())