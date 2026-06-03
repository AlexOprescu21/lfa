from parser import adauga_linii, creeaza_sectiuni
import random

def sectiuni_gramatica():
    linii = adauga_linii('gramatica.txt')
    d = creeaza_sectiuni(linii)
    sigma = []
    var = []
    reg = {}
    start = None
    
    if 'SIGMA' in d:
        sigma = d['SIGMA']
        
    if 'VAR' in d:
        for variabila in d['VAR']:
            variabila = variabila.split(', ')
            var.append(variabila[0])
            if 'S' in variabila:
                start = variabila[0]
                
    if 'REG' in d:
        for inlocuire in d['REG']:
            stare1, stare2 = inlocuire.split(', ')
            if stare1 not in reg:
                reg[stare1] = [stare2]
            else:
                reg[stare1].append(stare2)
                
    return sigma, var, reg, start

sigma, var, reg, start = sectiuni_gramatica()

current = start
print(current)

ok = True

while ok == True:
    ok = False
    for i in range(len(current)):
        s = current[i]
        if s in var:
            ok = True

            inlocuire = random.choice(reg[s])
            current = current[:i] + inlocuire + current[i+1:]
            
            print(current)
            break