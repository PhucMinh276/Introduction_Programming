import pandas as pd

data = {
    "ten_mon" : ["  Toan   Roi   Rac  ", "Lap Trinh   Python", "  Co So  Du Lieu  ", "Mang May   Tinh"],
    "ma_mon": ["IT-101", "IT.102", "IT-103", "IT.104"],
    "tin_chi": [3, 4, 3, 2],
    "ghi_chu": ["bat buoc", "bat buoc", "tu chon", "bat buoc"],
    "diem_gk": [7.5, 8.5, 9.0, 7.0],
    "diem_ck": [8.0, 9.0, 8.5, 7.5]
    }
df = pd.DataFrame(data = data,index = [1,2,3,4])
df["ten_mon"] =df["ten_mon"].str.strip().str.replace(r"\s+", " ",regex = True)
df["ma_mon"] = df["ma_mon"].str.replace("[-.]","",regex = True)
df["tong_diem"] = df["diem_gk"] + df["diem_ck"]
df = df.drop(columns = "ghi_chu")
df_loc = df[(df["tong_diem"] > 16) & (df["tin_chi"] >= 3)]
print("-----BANG SAU LOC-----")
print(df_loc)
df_sx = df.sort_values(by = ["tong_diem","tin_chi"],ascending = [True,False])
print("-----BANG SAU SX-----")
print(df_sx)
print("\n Gia tri tb cua diem gk la: ", df["diem_gk"].mean())
print("\n Gia tri max cua tong diem la: ", df["tong_diem"].max())
