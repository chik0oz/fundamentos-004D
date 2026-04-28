
arroba = False
dominio = False

for letra in "jav.programadorgmail.com":
    if (letra == "@" or letra == "."):
        arroba = True
        dominio = True

if (arroba and dominio):
    print("el correo es correcto")
else:
    print("el correo es incorrecto")
