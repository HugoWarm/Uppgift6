import os
import subprocess

subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

# 1.
name=["Abbe","Ludvig","Hugo","Ludvig","Abbe"]
for c in name:
    print(c)
# 2.
name[0]="Oliver"
print(name)
# 3.
name.append("Sam")
print(name)
# 4.
print(len(name))
# 5.
name.pop(1)
print(name)
# 6.

while True:
    answer = input("Lägg till ett namn\n0 för att avsluta ")
    if answer == "0":
        exit()
    name.append(answer)
    print(name)
    
