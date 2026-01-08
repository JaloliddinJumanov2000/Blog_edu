def tub_tekshiruvchi(n):
    try:
        boluvchilar = []
        if n < 2:
            return f"{n} tub emas"
        for i in range(2, n):
            if n % i == 0:
                boluvchilar.append(i)
        if len(boluvchilar) > 0:
            return {"bo'luvchilar": boluvchilar}
        else:
            return "Tub"
    except:
        return "Error "
print(tub_tekshiruvchi(10))





















# def tub_sonlar(n, m=2):
#     try:
#         natija = []
#         if n == 0:
#             return [0]
#         while n > 0:
#             natija.append(n % m)
#             n //= m
#         return natija[::-1]
#     except:
#         return "Error"
#
#
# print("Tub Sonlar:")
# print(f"10 (2-asosda): {tub_sonlar(10, 2)}")
# print(f"15 (2-asosda): {tub_sonlar(15, 2)}")
# print(f"255 (16-asosda): {tub_sonlar(255, 16)}")