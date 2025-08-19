import random
import time

i = 0

while True:
    passlen = int(input('saisissez la longueur du mots de passe souhaitée:'))
    if passlen < 4:
        print("La longueur du mot de passe doit être d'au moins 4 caractères.")
        continue

    lvl = int(input('saisissez le niveau de sécurité (0-4):'))
    if lvl == 0:
        s = '0123456789'
    elif lvl == 1:
        s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
    elif lvl == 2:
        s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz'
    elif lvl == 3:
        s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz-+.=@$€?!'
    elif lvl == 4:
        s = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz/*-+.&éè()_çà=~#{[}]|`@^%ù$€¨?;:,!'
    else:
        print('Niveau de securité invalide, veuillez réessayer')
        continue

    p = ''

    for j in range(passlen):
        p += random.choice(s)

    print(p)
    time.sleep(1.5)
    i += 1
    print('\n\n-- <MOT DE PASSE GÉNÉRÉ n°' + str(i) + '> --\n\n')