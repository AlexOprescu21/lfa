from parser import adauga_linii, creeaza_sectiuni

def sectiuni_dfa():
    linii = adauga_linii('pda.txt')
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

string = input()
ok = True

for s in string:
    if s not in sigma:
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
        
    elif key1 in transitions:
        stare, simbol = transitions[key1]
        if simbol != 'EPS':
            stiva.append(simbol)
        current_state = stare
        
    else:
        ok = False
        break

if current_state in acceptance_states and ok == True and stiva[-1] == '$':
    print("da")
else:
    print("nu")