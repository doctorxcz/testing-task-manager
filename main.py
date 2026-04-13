# Globální seznam pro úkoly
seznam_ukolu = []

def hlavni_menu():
    """
    Zobrazí hlavní menu a umožní uživateli vybrat možnost pro přidání, zobrazení nebo odstranění úkolu, nebo ukončení programu.
    Volba je validována a odpovídající funkce je volána na základě uživatelského vstupu. Program běží, dokud uživatel nezvolí ukončení.
    Pokud je zadána neplatná volba, uživatel je informován a je požádán o zadání znovu.
    """
    while True:
        print("\nSprávce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")

        # Volba uživatele
        volba = input("Vyberte možnost (1-4): ")

        if volba == "1":
            pridat_ukol()
        elif volba == "2":
            zobrazit_ukoly()
        elif volba == "3":
            odstranit_ukol()
        elif volba == "4":
            print("\nKonec programu.")
            break
        else:
            print("Neplatná volba, zkuste znovu.")

def pridat_ukol():
    """
    Přidá nový úkol do seznamu. Požádá uživatele o název a popis úkolu, validuje vstup a přidá úkol do seznamu.
    Dále informuje uživatele o úspěšném přidání úkolu nebo o chybě, pokud je vstup neplatný (neprázdný název a popis).
    """
    while True:
        ukol = input("Zadejte název úkolu: ")
        if not ukol:
            print("Úkol nemůže být prázdný.")
            continue
        break
        
    while True:    
        popis = input("Zadejte popis úkolu: ")
        if not popis:
            print("Popis nemůže být prázdný.")
            continue
        break

    seznam_ukolu.append((ukol, popis)) # Přidání úkolu do seznamu jako n-tice (název, popis)
    print(f"Úkol {ukol} byl přidán.")

def zobrazit_ukoly():
    """ Zobrazí všechny úkoly v seznamu. Pokud nejsou žádné úkoly, informuje uživatele.
    Vrací True, pokud jsou úkoly zobrazeny, a False, pokud nejsou žádné úkoly k zobrazení.
    """
    if not seznam_ukolu:
        print("Nejsou zde žádné úkoly.")
        return False
    else:
        print("Seznam úkolů:")
        for i, (u, p) in enumerate(seznam_ukolu, 1):
            print(f"{i}. {u} - {p}")
        return True

def odstranit_ukol():
    """ Odstranění úkolu podle indexu zobrazí všechny úkoly a požádá uživatele o
    zadání čísla úkolu, který chce odstranit z seznamu.
    Validuje vstup a odstraní úkol, pokud je zadán správný index.
    """

    if not zobrazit_ukoly():
        return 

    while True:
        index_data_raw = input("Zadejte číslo úkolu, který chcete odstranit: ")
        
        if not index_data_raw:
            print("Vstup nemůže být prázdný.")
            continue
            
        if not index_data_raw.isdigit():
            print("Neplatný vstup, zadejte číslo.")
            continue
        
        index_data = int(index_data_raw)
        
        if index_data < 1 or index_data > len(seznam_ukolu):
            print("Neplatný index, zadejte číslo mezi 1 a", len(seznam_ukolu))
            continue
        
        odstraneny_ukol = seznam_ukolu.pop(index_data - 1)
        print(f"Úkol {odstraneny_ukol[0]} odstraněn.")
        break

# Spuštění hlavního menu programu
hlavni_menu()