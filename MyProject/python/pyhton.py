u= int(input("число:"))
for i in range(u+1):
    if i%3==0:
        print(f"число {i} делиться на 3")
    elif i%3 == 0 and i%7==0:
        print(f"число {i} делиться на 3 и 7")
    elif i%7==0:
        print(f"число {i} делиться на 7")