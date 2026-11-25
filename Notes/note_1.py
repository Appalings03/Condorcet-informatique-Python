# exo 1
def comp_list(l1, l2):
    
    for x in l1:
        for y in l2:
            if x == y:
                return True
    return False

# exo 2
def remove_same(l):
    temp = l.copy()
    for i in range(len(l)):
        if l[i][0] == l[i][-1]:
            temp.remove(l[i])
    return temp

#exo 3

def new_key(d):
    value = 0
    for k in d:
        value += d[k]
    d[len(d)+1] = value
    return d

# exo 4

def mel_monge(ilist):
    try:
        if not isinstance(ilist, list) or len(ilist) < 2:
            raise ValueError("ilist doit être une liste d'au moins 2 éléments")
        
        mlist = ilist.copy()  # on ne modifie pas la liste d'origine
        
        # --- Passe 1 : gauche -> droite ---
        # On insère chaque élément au bon endroit dans la partie triée
        for i in range(1, len(mlist)):
            val = mlist[i]
            j = i - 1
            while j >= 0 and mlist[j] > val:
                mlist[j + 1] = mlist[j]
                j -= 1
            mlist[j + 1] = val
        
        # --- Passe 2 : droite -> gauche ---
        for i in range(len(mlist) - 2, -1, -1):
            val = mlist[i]
            j = i + 1
            while j < len(mlist) and mlist[j] < val:
                mlist[j - 1] = mlist[j]
                j += 1
            mlist[j - 1] = val
        
        # --- Passe 3 : gauche -> droite ---
        for i in range(1, len(mlist)):
            val = mlist[i]
            j = i - 1
            while j >= 0 and mlist[j] > val:
                mlist[j + 1] = mlist[j]
                j -= 1
            mlist[j + 1] = val
        
        return mlist
    
    except ValueError as e:
        print(f"Erreur : {e}")
        raise


if __name__ == "__main__":
    # Exo 1
    a = [17, 15, 89, 1]
    b = [56, 94, 8496, 2]
    c = comp_list(a, b)
    print(c)
    # Exo 2
    mots=['er','f','5','abc','aba','xyz','1221']
    print(remove_same(mots))
    # Exo 3
    d={0: 1, 1: 10, 2: 20}
    print(len(d))
    print(new_key(d))
    # Exo 4
    print(mel_monge([12, 5, 8, 2, 10, 1]))
    