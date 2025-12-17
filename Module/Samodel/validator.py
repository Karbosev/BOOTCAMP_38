def i(lst):
    return list(dict.fromkeys(lst))
def tt(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(tt(item))
        else:
            result.append(item)
    return result
def k(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]