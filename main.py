from Vue import client_vue,personnel,connexion_vue,offre_vue

import FreeSimpleGUI as sg

sg.theme('DarkTeal6')

if client_vue.interface_client(None):
    infos = connexion_vue.connexion()

    if infos:
        if infos['role'] =='client':
            client_vue.interface_client(infos)
        elif infos['role'] == 'personnel':
            personnel.vue_personnel(infos)
        else:
            offre_vue.offres_vue(infos['role'],infos)




