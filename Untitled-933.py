from tkinter import*
from tkinter import messagebox
from random import*

N=0
L=[]
Essais=0
inconnu=randint(0,1000)
screen=Tk()
screen.geometry("500x400+500+200")
screen.title("Devine le nombre")

Texte=Label(screen, text="Bonjour, On va jouer à un jeu...",font=("Times new roman",16))
Texte.pack(pady=50)
Entrée=Entry(screen,width=25)

def pair():
    global inconnu
    print(inconnu)
    screen2=Tk()
    screen2.title("Parité")
    screen2.geometry("250x100")
    if inconnu%2==0:
        Texte2=Label(screen2, text="Le nombre est pair",font=("Times new roman",16));Texte2.pack(pady=25)
    else:
        Texte2=Label(screen2, text="Le nombre est impair",font=("Times new roman",16));Texte2.pack(pady=25)

Bouton_paire=Button(screen,text="Parité",font=("Times new roman",10),command=pair)

def length():
    global inconnu
    print(inconnu)
    screen3=Tk()
    screen3.title("Longueur")
    screen3.geometry("250x100")
    if inconnu>=100:
        Texte3=Label(screen3, text="3 chiffres",font=("Times new roman",16));Texte3.pack(pady=25)
    elif 10<=inconnu<100:
        Texte3=Label(screen3, text="2 chiffres",font=("Times new roman",16));Texte3.pack(pady=25)
    elif inconnu<10:
        Texte3=Label(screen3, text="1 chiffre",font=("Times new roman",16));Texte3.pack(pady=25)

Bouton_plus_3_chiffres=Button(screen,text="Longueur",font=("Times new roman",10),command=length)

def getin():
    global Essais
    Ent=Entrée.get().strip()
    Entrée.delete(0,"end")
    Essais+=1
    
    global inconnu
    try:
        Ent=int(Ent)
        print(Ent)
        if inconnu<Ent:
            if inconnu==Ent:
                if Essais==1:
                    Texte.config(text="BRAVO !!!!! ")
                    messagebox.showinfo("Félicitations","2 millions $ ont été crédité sur votre compte<\
                        Banque Wells Fargo Nouveau solde : 2.000.000$\
                        Num. de carte : 9462-345-2130 \
                        Code PIN : 7482 ")
                else:
                    Texte.config(text="BRAVO !!!!! ")
            elif (Ent-inconnu)>100:
                Texte.config(text="Non, c'est BIEN plus loin... ")
            elif 100>(Ent-inconnu)>10:
                Texte.config(text="Non... mais t'es pas loin ! ")
            else:
                Texte.config(text="Tu y es presque ! ")
        else:
            if inconnu==Ent:
                if Essais==1:
                    Texte.config(text="BRAVO !!!!! ")
                    messagebox.showinfo("Félicitations","2 millions $ ont été crédité sur votre compte<\
                        Banque Wells Fargo Nouveau solde : 2.000.000$\
                        Num. de carte : 9462-345-2130 \
                        Code PIN : 7482 ")
                else:
                    Texte.config(text="BRAVO !!!!! ")
            elif (inconnu-Ent)>100:
                Texte.config(text="Non, c'est BIEN plus loin... ")
            elif 100>(inconnu-Ent)>10:
                Texte.config(text="Non... mais t'es pas loin ! ")
            else:
                Texte.config(text="Tu y es presque ! ")
    except ValueError:
            Texte.config(text="Un entier... ")
            messagebox.showwarning("Erreur", "Entre un entier !")
    
Bouton_valider=Button(screen,text="Valider",font=("Times new roman",10),command=getin)

def commence():
    Entrée.pack()
    Bouton_lequel_ok.pack_forget()
    
    global inconnu   
    
    Texte.config(text="Les boutons vont te donner des indices... Clique les ! ")
    Bouton_valider=Button(screen,text="Valider",font=("Times new roman",10),command=getin);Bouton_valider.pack(pady=5)
    Bouton_paire=Button(screen,text="Parité",font=("Times new roman",10),command=pair);Bouton_paire.pack(pady=20)
    Bouton_plus_3_chiffres=Button(screen,text="Longueur",font=("Times new roman",10),command=length);Bouton_plus_3_chiffres.pack()
     
def lequel():
    global N
    N+=1
    Texte.config(text="Devine le nombre !")
    Bouton_lequel_ok.config(text="Okay")
    if N>=1 :
        Bouton_lequel_ok.config(command=commence)

Bouton_lequel_ok=Button(screen, text="Lequel ?", font=("Times new roman",10),command=lequel)
Bouton_lequel_ok.pack()

mainloop()