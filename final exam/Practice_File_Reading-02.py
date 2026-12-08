import pandas as pd

data = {
   "ten_xe": ["  Wave   Alpha  ", "Air   Blade   160", "  Vision   2025  ", "Exciter   155  "],
"bien_so": ["77-K1.123", "77.K2-456", "77-K3.789", "77.K4-012"],
"so_km": [1200, 2500, 800, 3200],
"tinh_trang": ["moi", "da qua su dung", "moi", "da qua su dung"],
"gia_niem_yet": [18.5, 56.0, 31.0, 48.0],
"phi_ra_bien": [2.5, 4.0, 3.0, 3.5]}

df = pd.DataFrame(data = data,index = [100,200,300,400])
df["ten_xe"] = df["ten_xe"].str.strip().str.replace(r"\s+", " ", regex = True)
df["bien_so"] = df["bien_so"].str.replace(r"[- .]","",regex = True)
df["tong_gia"] = df["gia_niem_yet"] + df["phi_ra_bien"]
df = df.drop(columns = "tinh_trang")
df_loc = df[(df["tong_gia"] > 35) & (df["so_km"] >= 2000)]
print("----DS SAU LOC----")
print(df_loc)
df_sx = df.sort_values(by = ["tong_gia","so_km"], ascending = [False,True])
print(df_sx)
print("gia tri tb", df["gia_niem_yet"].mean())
print("gia tri max", df["tong_gia"].max())