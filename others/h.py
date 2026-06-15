"""#nom= input("Entrer voter nom: ")
nom=""
while len(nom)==0:
    nom= input("Entrer voter nom: ")

age= input("Entrer votre âge: ")

try:
    age_proc=int(age)+1  
    
except:  # noqa: E722
    print("votre age doit être un nombre !")
else:
    print (f"vous êtes {nom} et vous avez: {age}")
    print(f"Vous aurez: {age_proc} ans")

    """
def demande_nom():
    nom=""
    while len(nom)==0:
        nom= input("Entrer votre nom: ")
    return nom

def demande_age(nom_personne):
    age=0
    while age == 0:
        age_str=input(nom_personne+" votre age: ")
        try:
            age=int(age_str)  
    
        except:  # noqa: E722
            print("votre age doit être un nombre !")
    return age

#def aff():
nom1 = demande_nom()
age1 = demande_age(nom1)
nom2 = demande_nom()
age2 = demande_age(nom2)   
print (f"vous êtes {nom1} et vous avez: {age1} ans")
print(f"Vous aurez: {age1+1} ans")
print (f"vous êtes {nom2} et vous avez: {age2} ans")
print(f"Vous aurez: {age2+1} ans")


#aff()
"""print (f"vous êtes {nom} et vous avez: {age}")
print(f"Vous aurez: {age+1} ans")"""