def lista_gyakorlasa():
    lista = []
    while True:
        raw = input("Kérek egy szöveget (vagy 'a' a kilépéshez): ").strip()
        szoveg = raw.replace("@", "a")
        # ha szeretnéd, hogy 'A' is kilépjen, használd: if szoveg.lower() == "a":
        if szoveg == "a":
            break
        lista.append(szoveg)
    print("A megadott szövegek listája:", lista)
    return lista