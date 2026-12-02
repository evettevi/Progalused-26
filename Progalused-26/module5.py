



print("*** Arvu uurimine ***")
print()
while True:                        #panin kooloni peale while True
    try:
        arv = abs(int(input("Sisesta täisarv => ")))    #panin ühe sulu juurde lõppu
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:                                  #pole juttumärke vaja
    print("Nulliga pole mõtet midagi teha")
                                                 # lisasin vahe 
else:         
    b = arv
    summa = 0
    suurim = 0                 #võtsin ühe võrdlusmärgi ära
                                  # lisasin vahe
    while b > 0:
        number = b % 10        #vale märk pantud
        summa += number      #vahetasin plussi ja võrdlusmärgi kohad
        if number > suurim:    #vahetasin märgi suurem kuiga
            suurim = number
        b = b // 10
    
    print("Numbrite summa:", summa)     #panin koma enne summat
    print("Suurim number: ", suurim)
    print()
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
                                           #lisasin vahe
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:                 #lisasin ühe võrdlusmärgi
        print("Arv on palindroom")   #juttumärke pole lõpus
    else:
        print("Arv ei ole palindroom")



        #lisaülesanne 
        #Kontrolli numbrite summa abil, kas arv jagub 3-ga. Arv jagub 3-ga, kui tema numbrite summa jagub 3-ga.
        
        

        arv = int(input("Sisesta täisarv: "))
b = abs(arv)                         # abs() teeb nii, et kood töötab ka negatiivsete arvudega
summa = 0

while b > 0:
  summa = summa + b % 10            # lisab viimase numbri summale
  b = b // 10                     # eemaldab viimase numbri

print("Numbrite summa:", summa)

if summa % 3 == 0:
  print("Arv jagub 3-ga")
else:
  print("Arv ei jagu 3-ga")
 