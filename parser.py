def adauga_linii(fisier):
    linii = []
    with open(fisier, 'r') as f:
        for linie in f:
            linie = linie.strip()
            if linie:
                linii.append(linie)
    return linii


def creeaza_sectiuni(linii):
    d = {}
    d['comments'] = []
    sectiune = None
    for linie in linii:
        if linie.startswith('#'):
            d['comments'].append(linie)
        else:
            if linie[0] == '[':
                sectiune = linie[1:-1]
                if sectiune not in d:
                    d[sectiune] = []
            else:
                if sectiune is not None:
                    d[sectiune].append(linie)
    return d