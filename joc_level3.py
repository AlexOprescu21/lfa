from parser import adauga_linii, creeaza_sectiuni

def sectiuni_dfa():
    linii = adauga_linii('joc_level3.txt')
    d = creeaza_sectiuni(linii)
    sigma = []
    gamma = []
    states = []
    transitions = {}
    initial_state = None
    acceptance_states = []
    if 'SIGMA' in d:
        sigma = d['SIGMA']
    if 'GAMMA' in d:
        gamma = d['GAMMA']
    if 'STATES' in d:
        for stare in d['STATES']:
            stare = stare.split(', ')
            states.append(stare[0])
            if 'F' in stare:
                acceptance_states.append(stare[0])
            if 'S' in stare:
                initial_state = stare[0]
    if 'TRANSITIONS' in d:
        for tranzitie in d['TRANSITIONS']:
            stare1, simbol, vf_stiva, stare2, vf_nou = tranzitie.split(', ')
            transitions[(stare1, simbol, vf_stiva)] = (stare2, vf_nou)
    return sigma, gamma, states, transitions, initial_state, acceptance_states
    
sigma, gamma, states, transitions, initial_state, acceptance_states = sectiuni_dfa()

current_state = initial_state

stiva = []
stiva.append('$')

ok = True
end = False

while end == False:
    if stiva:
        if stiva[-1] == '$':
            print(f"Te aflii in camera {current_state} si nu ai nimic in inventar! Ai nevoie de potiune pentru a ajunge in gradina!")
        elif stiva[-1] == 'KEY':
            print(f"Te aflii in camera {current_state} si ai o cheie in inventar! Foloseste-o pentru a lua potiunea!")
        elif stiva[-1] == 'POTION':
            print(f"Te aflii in camera {current_state} si ai o potiune in inventar! Trebuie sa ajungi in gradina!")
    print("Poti merge in urmatoarele camere: ")
    for litera in sigma:
        if (current_state, litera, 'EPS') in transitions:
            print(f"{transitions[(current_state, litera, 'EPS')][0]} apasand tasta {litera}")
        elif (current_state, litera, 'POTION') in transitions and stiva[-1] == 'POTION':
            print(f"{transitions[(current_state, litera, 'POTION')][0]} apasand tasta {litera}, aceasta fiind camera finala")

    if stiva[-1] == '$' and (current_state, 'P', '$') in transitions:
        print(f"Poti lua cheia apasand tasta P")
    elif stiva[-1] == 'KEY' and (current_state, 'P', 'KEY') in transitions:
        print(f"Poti lua potiunea apasand tasta P")

    print("Introdu tasta")
    s = input()
    if s not in sigma:
        print("Simbol invalid")
        ok = False
        break
    key = (current_state, s, stiva[-1])
    key1 = (current_state, s, 'EPS')
    if key in transitions:
        stare, simbol = transitions[key]
        if stiva[-1] != 'EPS':
            stiva.pop()
        if simbol != 'EPS':
            stiva.append(simbol)

        current_state = stare 
    elif key1  in transitions:
        stare, simbol = transitions[key1]
        if simbol!='EPS':
            stiva.append(simbol)
        current_state = stare
    else:
        ok = False
        break

    if(current_state in acceptance_states):
        end = True

if ok == True and current_state in acceptance_states:
    print("Felicitari! Ai ajuns in gradina si ai castigat jocul")
else:
    print("Din pacate ai pierdut!")