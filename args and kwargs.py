# def yigindi(*son):
#
#     jami = 0
#     for son in son:
#         jami += son
#     return jami
#
# print(yigindi(1, 2, 3, 10, 100, 1000))









# Dictionary
# (key:value)
# (kalit:qiymat)
# **kwargs - keyword arguments


def talaba(**malumotlar):
    """Talaba haqida barcha ma'lumotlarni ko'rsatadi"""
    print(f"Ma'lumotlar: {malumotlar}")
    print(f"Type: {type(malumotlar)}")
    print("\nTalaba to'liq ma'lumoti: ")

    for kalit, qiymat in malumotlar.items():
        print(f"  {kalit}: {qiymat}")


# Turli xil keyword argumentlar
talaba(ism="Ali", yosh=20, fakultet="IT", kurs=2)
print("\n" +  "="*40 + "\n")
talaba(ism="Madina", yosh=19, manzil="Toshkent", telefon="+998901234567")





























