def array_diff(a, b):
    
    set_b = set(b)
    
#     res = []
    
#     for num in a:
#         if num not in set_b:
#             res.append(num)
    
    res = [num for num in a if num not in set_b]
    
    print(res)
    
    return res



# =============================================================================

def array_diff(a, b):
    return [x for x in a if x not in b]

def array_diff(a, b):
    return [x for x in a if x not in set(b)]