from collections import OrderedDict

def remove_extras(lst):
    final=[]
    for x in lst:
        if x !=final:
            final.append(x)
    return final
    pass
