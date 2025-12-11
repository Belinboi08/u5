import os 
os.system("cls")


while True:
    user_input = input("Mata in en siffra! Mata på! mata på! mata på!")
    if user_input.isdigit():
        print("Tack för att du matade på!")
        break
    else:
        print("Fel du måste bara mata på siffror ")

lägsta = 1
högsta = 13

print("Skriv ett tal mellan 1 och 13. Skirv q för att avsluta spelet")

while True: 
    user_input2 = input("Ditt tal: ")
    if user_input2.lower() == 'q':
        print("Spelt är avsluat")
        break
    elif user_input2.isdigit():
        tal = int(user_input2)
        if 1 <= tal <=13:
            if tal > högsta: 
                högsta = tal 
            if tal < lägsta:
                lägsta = tal 
            print(f"Högsta: {högsta}, Lägsta: {lägsta}")
        else: 
            print("Du måste skriva ett tal mellan 1 och 13")
    else:
        print("Fel! Skriv bara siffor eller q för att avsluta.")

ordet = input("Skriv ett ord: ")
max_bokstäver = 5

if len(ordet) > max_bokstäver:
        print(ordet[:max_bokstäver] +"...")
else:
         print(ordet)