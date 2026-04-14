import FreeSimpleGUI as sg

layout = [
        [sg.Image(filename='loic.png',key='moi',enable_events=True)],
        [sg.Text("Loic")]
    ]

window = sg.Window("Catalogue",layout,location=(10,10),element_padding=(30,20),margins=(30,20))

while True:
    event,values = window.read()

    if event == sg.WIN_CLOSED:
        break
    if event == 'moi':
        window['moi'].update(visible = False)

window.close()

