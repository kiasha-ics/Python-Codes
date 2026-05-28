import random

l = ["sang","kaghaz","gheichi"]
d = random.choice(l)    
a = input("yeki ra entekhab kon(sang,kaghaz,gheichi):")
print(f"doshman : {d}")
if d == a:
    print("BAZI MOSAVI SHOD")
    
    
if (d == "sang") and (a == "kaghaz"):
    print("TO BAZI RA BORDI")
    
    
if (d == "kaghaz") and (a == "gheichi"):
    print("TO BAZI RA BORDI")
    
    
    
if (d == "gheichi") and (a == "sang"):
    print("TO BAZI RA BORDI")
    
    
    
if (d == "kkaaghaz") and (a == "sang"):
    print("TO BAZI RA BAKHTI")
    
    
    
if (d == "gheichi") and (a == "kaghaz"):
    print("TO BAZI RA BAKHTI")
    
    
    
if (d == "sang") and (a == "gheichi"):
    print("TO BAZI RA BAKHTI")








