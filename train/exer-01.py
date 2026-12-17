def name_test(s):
    clean = s.strip().title()
    if len(clean) < 5:
        loai = "Ten ngan"
    elif 5<=len(clean) <=10:
        loai = "Ten vua"
    elif len(clean) > 10:
        loai = "Ten dai"
    return clean, loai
    
ds_test = ["  quach minh phuc  ", "  an  ", "  real madrid   "]
for data in ds_test:
    new_name, loai = name_test(data)
    print(f"Ten: {new_name} -> {loai}")