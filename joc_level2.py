from parser import adauga_linii, creeaza_sectiuni

def sectiuni_dfa():
    linii = adauga_linii('joc_level2.txt')
    d = creeaza_sectiuni(linii)
    sigma = []
    states = []
    transitions = {}
    initial_state = None
    acceptance_states = []
    if 'SIGMA' in d:
        sigma = d['SIGMA']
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
            stare1, simbol, stare2 = tranzitie.split(', ')
            transitions[(stare1, simbol)] = stare2
    return sigma, states, transitions, initial_state, acceptance_states
    
sigma, states, transitions, initial_state, acceptance_states = sectiuni_dfa()

current_state = initial_state

ok = True
end = False

while end == False:
    print(f"Esti in camera {current_state}")
    for litera in sigma:
        if (current_state, litera) in transitions:
            print(f"Poti merge in camera {transitions[(current_state, litera)]} apasand tasta {litera}")
    s = input()
    if s not in sigma or (current_state, s) not in transitions:
        ok = False
        break
    current_state = transitions[(current_state, s)]
    if current_state in acceptance_states:
        end = True

if current_state in acceptance_states and ok == True:
    if(current_state == 'GARDEN_WITH_P'):
        print("da")
    else:
        print("nu")