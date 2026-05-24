import FreeSimpleGUI  as sg
from . import client_vue
import os ,sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from Controleur import Session , utilisateur_controleur

con = Session.Connection("test")



def creer_un_compte(): 
    
    layout = [
        [sg.Text("Bienvenue sur ...",justification='center',font=("Helvetica", 16, "bold"),expand_x=True,pad=(0,6),text_color="blue")],
        [sg.HorizontalSeparator()],
        [sg.Text("Nom*:",size=(12,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.Input(key='nom',size=(25,1))],
        [sg.Text("prenom*:",size=(12,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.Input(key='prenom',size=(25,1))],
        [sg.Text("Email*:",size=(12,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.Input(key='mail',size=(25,1))],
        [sg.Text("Contact*:",size=(12,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.Input(key='tel',size=(25,1))],
        [sg.Text("Mot de passe*:",size=(12,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.Input(key='mdp',password_char='*',size=(25,1))],
        
        [sg.Button("S'inscrire",key='auth',size=(15,1),button_color='white on teal',pad=(30,8)),sg.Button("Se Connecter",key='con',size=(15,1),pad=(30,8))]
    ]

    window = sg.Window("Creer Mon compte",layout,element_justification='center',margins=(30,30))

    while True:

        event,values = window.read()
        if event == sg.WIN_CLOSED:
            break
        if event == 'con':
            window.close()
            connexion()
            break
        
        if event == 'auth':
            if len(values['mdp']) and len(values['mdp'])<  6 :
                sg.popup("Votre mot de passe doit contenir au moins 06 caracterer !")
            elif len(values['tel']) < 10:
                sg.popup("votre numero de telephone ne contient pas assez de chiffre")
            elif  len (values['tel']) >10 :
                sg.popup("votre numero de telephone contient trop de chiffre")

            elif not "@" in values['mail'] or "." not in values['mail'] : 
                sg.popup_error("Votre adresse email n'est pas valide , veuillez reessayer!")
            else :
                try:
                    utilisateur_controleur.ajout_client(values['nom'],values['prenom'],values['mail'],values['tel'],values['mdp'])
                    sg.popup(f"Bienvenue {values['nom']} votre compte a ete creer avec succes !")
                    user = {
                        "nom":values['nom'],
                        "prenom":values['prenom'],
                        "mail":values['mail'],
                        "role":"client"
                    }
                #on vide les valeurs dans les champs !
                    window['nom'].update('')
                    window['prenom'].update('')
                    window['mail'].update('')
                    window['tel'].update('')
                    window['mdp'].update('')

                    window.close()
                    client_vue.interface_client(user)
                    
                except Exception as e :
                    sg.popup_error(str(e))

    window.close()

def connexion():

    layout = [
    [sg.Text("Bienvenue sur ... !",justification='center',font=("Helvetica", 16, "bold"),expand_x=True,pad=(0,12))],
    [sg.HorizontalSeparator()],
    [sg.Text("E-Mail:",size=(8,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.InputText(key='mail',size=(25,1))],
    [sg.Text("Mot de passe:",size=(10,1),font=("Helvetica",12,"bold"),pad=(0,12)),sg.InputText(key='mdp',password_char='*',size=(25,1))],
    [sg.Button("Connexion",key='connect',size=(15,1),button_color='white on teal',pad=(30,8)),sg.Button("S'inscire",key='creer',size=(15,1),pad=(30,8))]

    ]
    window = sg.Window("Authentification",layout,element_justification='center',margins=(30,30))
    user = None

    while True :
        event,values = window.read()

        if event == sg.WIN_CLOSED :
            break
        if event == 'connect':
            try:
                user = con.connexion(values['mail'],values['mdp'])
                if not user :
                    sg.popup("Vous n'avez pas de compte , veuillez en creer un  merci ! ")
                else :
                    window.hide()
                    sg.popup("Bienvenue|Welcome !!")
                    window['mail'].update('')
                    window['mdp'].update('')
            
                    window.close()
                    break

            except Exception as e :
                    sg.popup_error(str(e))
            
        if event == 'creer':
            window.close()
            creer_un_compte()
            break

    window.close()

    return user


            
            

    