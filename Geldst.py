## Das Programm gibt eine optimale Stückelung eines Geldbetrags mit
##möglichst wenig Scheinen und Münzen aus 

##Eingabe des Geldbetrags G

G=int(input("der Geldbetrag ist:"))


## Bestimmung der Stückelung des Geldbetrags mit
##möglichst wenig Scheinen und Münzen

if G>=50 :
   S50=G//50
   print("Die Anzahl der 50€ Scheinen für dieses Geldbetrag ist:",S50)
   G=G%50
if 20<=G<50:
   S20= G//20
   print("Die Anzahl der 20€ Scheinen für dieses Geldbetrag ist:",S20)
   G=G%20
if 10<=G<20:
   S10= G//10 
   print("Die Anzahl der 10€ Scheinen für dieses Geldbetrag ist:",S10)
   G=G%10
if 5<=G<10:
   S5= G//5 
   print("Die Anzahl der 5€ Scheinen für dieses Geldbetrag ist:",S5)
   G=G%5
if 2<=G<5:
   M2= G//2 
   print("Die Anzahl der 2€ Münzen für dieses Geldbetrag ist:",M2)
   G=G%2 
if 1<=G<2:
   M1= G//1 
   print("Die Anzahl der 1€ Münzen für dieses Geldbetrag ist:",M1)