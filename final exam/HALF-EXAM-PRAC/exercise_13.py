a = list(map(int,input().split()))
def doi_xung(b):
    return str(b) == str(b)[::-1]
b = int(input("Nhap so can kiem tra kha doi xung: "))
if doi_xung(b):
    print(f"{b} la so doi xung")
else:
    print("khong phai la so doi xung")
def dem_chan(a):
    count = 0
    for i in a:
        if i % 2 == 0:
            count += 1
    return count
def dem_le(a):
    count = 0
    for i in a:
        if i % 2 != 0:
            count += 1
    return count
def dem_so_chia_5(a):
    count = 0
    for i in a:
        if i % 5 == 0:
            count += 1
    return count
def so_nguyen_to(n):
    if n < 2:
        return "khong phai la so nguyen to"
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            count += 1
    if count == 2:
        return "la so nguyen to"
    else:
        return "khong phai la so nguyen to"
def dem_snt(a):
    count4 = 0
    for i in a:
        if so_nguyen_to(i) == "la so nguyen to":
            count4 += 1
    return count4
print("---------------------")
print("day a co so so chan la:",dem_chan(a))
print("day a co so so le la:",dem_le(a))
print("day a co so so chia het cho 5 la:",dem_so_chia_5(a))
print("day a co so so nguyen to la:",dem_snt(a))