import os
import subprocess

subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

# # 1.
# name=["Abbe","Ludvig","Hugo","Ludvig","Abbe"]
# for c in name:
#     print(c)
# # 2.
# name[0]="Oliver"
# print(name)
# # 3.
# name.append("Sam")
# print(name)
# # 4.
# print(len(name))
# # 5.
# name.pop(1)
# print(name)
# # 6.

# while True:
#     answer = input("Om du vill lägga till ett namn skriv L\n0 för att avsluta\nAllt annat för att ta bort namn\n")
#     if answer.upper() =="L":
#         till=input("Vilket namn vill du lägga till?")
#         name.append(till)
#         print(name)
#     elif answer == "0":
#         exit()
#     else:
#         print(name)
#         bort=int(input("skriv nummret på namnet du vill ta bort"))
#         name.pop(bort-1)
    
namesages=[["Hugo",17],["Sam",13],["Oliver",67]]
while True:

    print(namesages)
    num = int(input("Skriv nummret på den du vill ändra: "))
    choise = input("Vill du Ändra ålder eller namn? ")
    
    if choise.upper() == "NAMN":
        change = input("Vill du byta ut det med? ")
        namesages[num-1].pop(0)
        namesages[num-1].insert(0,change)
    elif choise.upper() == "ÅLDER":
        change = int(input("Vill du byta ut det med? "))
        namesages[num-1].pop(1)
        namesages[num-1].insert(1,change)




print(namesages)