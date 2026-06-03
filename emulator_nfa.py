from parser import adauga_linii, creeaza_sectiuni

def sectiuni_nfa():
    linii = adauga_linii('nfa.txt')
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
            if (stare1, simbol) not in transitions:
                transitions[(stare1, simbol)] = [stare2]
            else:
                transitions[(stare1, simbol)].append(stare2);
    return sigma, states, transitions, initial_state, acceptance_states

def epsilon(current_states, transitions):
    result = set(current_states)
    lista = list(current_states)
    while lista:
        stare = lista.pop()
        if (stare, 'eps') in transitions:
            for stare1 in transitions[(stare, 'eps')]:
                if stare1 not in result:
                    result.add(stare1)
                    lista.append(stare1)
    return result


    
sigma, states, transitions, initial_state, acceptance_states = sectiuni_nfa()

current_states = epsilon([initial_state], transitions)

string = input()
ok = True

for s in string:
    next_states = set()

    if s not in sigma:
        ok = False
        break
    for stare in current_states:
        if (stare, s) in transitions:
            for x in transitions[(stare, s)]:
                next_states.add(x)
    if not next_states:
        ok = False
        break
    current_states = epsilon(next_states, transitions)

gasit = False

if ok:
    for stare in current_states:
        if stare in acceptance_states:
            gasit = True

if gasit == True:
    print("da")
else:
    print("nu")