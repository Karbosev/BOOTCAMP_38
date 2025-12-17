import re
def email(krasava):
    alihan = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(alihan, krasava))
def password(parol):
    if len(parol) < 8:
        return False
    hi = any(ch.isdigit() for ch in parol)
    hai = any(ch.isalpha() for ch in parol)
    return hi and hai
def phone(tel):
    return tel.startswith('+996') and len(tel) == 13 and tel[1:].isdigit()