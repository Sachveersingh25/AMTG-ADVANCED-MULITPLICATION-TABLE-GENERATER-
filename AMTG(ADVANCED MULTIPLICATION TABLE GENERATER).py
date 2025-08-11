#IMPORTING MODULES
from colorama import init,Fore,Style
import time

#DONT LET COLORS MIX AFTER EACH TEXT
init(autoreset=True)


#USERINPUT
N = int(input(Fore.LIGHTWHITE_EX+"ENTER YOUR NUM : "))
R = int(input(Fore.LIGHTWHITE_EX+"ENTER THE RANGE : "))
print()

time.sleep(1)
print(Fore.LIGHTMAGENTA_EX+"PRINTING THE TABLE...")
print()

time.sleep(2)

#LOOP TO PRINT THE TABLE
for i in range(1,R+1):
    print(f"{Fore.LIGHTCYAN_EX}{N}{Fore.LIGHTMAGENTA_EX}  x  {Fore.LIGHTCYAN_EX}{i}{Fore.LIGHTWHITE_EX}  =  {Fore.RED}{N*i}")
    time.sleep(0.3)
print()
print(Fore.LIGHTWHITE_EX+"TABLE PRINTED !")
time.sleep(0.5)


#USERINPUT ASKING USER TO SAVE THE TABLE AS FILE OR NOT
filesave = input(Fore.BLUE+"Do you want me to save this table to file ? (y/n): ").lower()
if filesave == "y":
    filename = f"TABLE_OF_{N}_RANGE_{R}.txt"
    with open(filename , "w") as f:
        for i in range(1,R+1):
            f.write(f"{N} x {i} = {N*i}\n")

    time.sleep(2)
    print(Fore.LIGHTWHITE_EX+"FILE SAVED !")
    print(Fore.BLUE+"Thanks for using AMTG")

else:
    print(Fore.RED+"Ok ! Table not saved")
    print(Fore.LIGHTMAGENTA_EX+"Thanks for using AMTG")