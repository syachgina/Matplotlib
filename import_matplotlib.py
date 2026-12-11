import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ====================================
# MEMBACA FILE CSV
# ====================================
df = pd.read_csv(
    "data_penjualan_catur.csv",
    sep=';'
)

# ====================================
# MENAMPILKAN DATA
# ====================================
print("DATA AWAL")
print(df.head())

print("\nNAMA KOLOM")
print(df.columns)

print("\nINFO DATA")
print(df.info())
      
# ====================================
# MEMBUAT KOLOM TOTAL
# ====================================
df["Total"] = np.multiply(
    df["Jumlah"],
    df["Harga Satuan"]
)

# ====================================
# MEMBUAT KATEGORI
# ====================================
df["Kategori"] = np.where(
    df["Total"] > 1000000,
    "Tinggi",
    "Rendah"
)

print("\nDATA SETELAH DITAMBAH TOTAL")
print(df.head())

# ====================================
# FILTER DATA CABANG
# ====================================
def tampil_cabang(nama):
    return df[df["Cabang"] == nama]

print("\nDATA CABANG JAKARTA")
print(tampil_cabang("Jakarta"))

print("\nDATA CABANG SURABAYA")
print(tampil_cabang("Surabaya"))

# ====================================
# GRAFIK LINE TOTAL PENJUALAN
# ====================================
plt.figure(figsize=(10,5))

plt.plot(
    df["Total"],
    marker='o',
    linestyle='--'
)

plt.title("Grafik Total Penjualan")
plt.xlabel("Transaksi")
plt.ylabel("Rupiah")

plt.grid(True)

plt.show()

# ====================================
# GRAFIK BATANG PER CABANG
# ====================================
cabang = df.groupby("Cabang")["Total"].sum()

plt.figure(figsize=(8,5))

plt.bar(
    cabang.index,
    cabang.values
)

plt.title("Total Penjualan per Cabang")
plt.xlabel("Cabang")
plt.ylabel("Total Penjualan")

plt.show()

# ====================================
# GRAFIK PIE PRODUK
# ====================================
produk = df.groupby("Produk")["Jumlah"].sum()

plt.figure(figsize=(8,8))

plt.pie(
    produk.values,
    labels=produk.index,
    autopct='%1.1f%%'
)

plt.title("Komposisi Produk")

plt.show()

# ====================================
# SCATTER PLOT
# ====================================
plt.figure(figsize=(8,5))

plt.scatter(
    df["Jumlah"],
    df["Harga Satuan"]
)

plt.title("Jumlah vs Harga")
plt.xlabel("Jumlah")
plt.ylabel("Harga")

plt.grid(True)

plt.show()