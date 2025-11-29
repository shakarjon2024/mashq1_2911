# 1 - misol
sozlar = ["apple", "banana", "cherry", "avocado", "grape", "strawberry"]

filtrlash_sharti = lambda x: len(x) > 5 and 'a' in x


natija_1 = list(filter(filtrlash_sharti, sozlar))

print(f"Boshlang'ich ro'yxat: {sozlar}")
print(f"Filtrlangan ro'yxat: {natija_1}")


# 1 - misol
sozlar = ["apple", "banana", "cherry", "avocado", "grape", "strawberry"]

filtrlash_sharti = lambda x: len(x) > 5 and 'a' in x


natija_1 = list(filter(filtrlash_sharti, sozlar))

print(f"Boshlang'ich ro'yxat: {sozlar}")
print(f"Filtrlangan ro'yxat: {natija_1}")



# 2 - misol
roy = [3, 126, 4.21, 701, 99.9, 1001, 100, 7]

def uch_xonali(n):
    return isinstance(n, int) and 100 <= n <= 999


natija_2 = list(filter(uch_xonali, roy))

print(f"Boshlang'ich ro'yxat: {roy}")
print(f"Filtrlangan ro'yxat: {natija_2}")



# 3 - misol
manzillar = ["google.com", "example.uz", "test.uz", "mail.ru", "uzbekistan.com", "my.uz"]

filtrlash_sharti = lambda x: x.endswith('.uz')


natija_3 = list(filter(filtrlash_sharti, manzillar))

print(f"Boshlang'ich ro'yxat: {manzillar}")
print(f"Filtrlangan ro'yxat: {natija_3}")






















