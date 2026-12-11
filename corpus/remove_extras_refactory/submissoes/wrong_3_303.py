from collections import OrderedDict

def remove_extras(lst):
    a = []
    for i in lst:
        if i in a:
            continue
        a.extend(i)
    return a
    
