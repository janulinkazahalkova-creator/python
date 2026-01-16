
print("vítejte v mé adventurní hře")
jmeno = input("zadejte své jméno")
print(f"ahoj hráčí:{jmeno}")
#zde bude první smyčka WHILE
while True:
     input("pro pokračování stiskni ENTER")
     print("Probudil jsi se v neznámé krajině bez lidí a přemýšlíš kam pujdeš")
     print("1) půjdu do obchodu.")
     print("2) půjdu do nemocnice.")
     volba = input("zadej jednu z možností")
     if volba == "1":
          #zde bude druhá smycka WHILE
          while True
               print("našel jsi staré jídlo")
               print("vypadá plesnivě, co uděláš")
               print("1) risknu to A sním to")
               print("2) neriskuji a jdu hledat dál hladový")
               volba = input("zadej jednu z možností")
               if volba == "1":
                    print("cítíš se vpořádku")
                    print("uslyšíš zvonek obchodu *cink*")
                    print("1) schováš se")
                    print("2) jdeš se kouknout kdo to je")
                    volba = input("zadej jednu z možností")
                    if volba == "1":
                         print("přežil jsi- vyhrál jsi")  
                         input("dosel jsi na konec pribehu stiskni enter")
                         break
                    elif volba == "2":
                         print("muž na tebe vyskoči z rohu a bodne tě")
                         print("umřel jsi- prohrál jsi")  
                         input("dosel jsi na konec pribehu stiskni enter")
                    else:
                         continue
               elif volba == "2":
                    print("šel jsi se kouknout do kuchynských potřeb pro nože")
                    print("rozhlížíš se ale někdo tě chytne ze zadu a svrhne tě na zem")
                    print("1) rozhodnu se bojovat")
                    print("2) uteču")
                    volba = input("zadej jednu z možností")
                    if volba == "1":
                         print(" bojoval jsi a on tě uškrtil")
                         print("umřel jsi- prohral jsi")
                         input("dosel jsi na konec pribehu stiskni enter")
                         break
                    elif volba == "2":
                         print("utekl jsi prycč")
                         print("přežil jsi- vyhral jsi")
                    else:
                         continue
     elif volba == "2":
          while True:
               print("našel jsi léky")
               print("bolí tě hlava, co uděláš")
               print("1) dám si je")
               print("2) nedám si je a přežiju bolest")
               volba = input("zadej jednu z možností")
               if volba == "1":
                    print("byly to halucenogeny")
                    print("před očima se ti zjeví létající kočka a okolo tebe se objeví nový svět")
                    print("1) zeptám se ji kam mám jít dál")
                    print("2) zeptáš se jí kde jsi")
                    volba = input("zadej jednu z možností")
                    if volba == "1":
                         print("rekne mi že mám jít po cestě dál až narazím na čajový dýcvhánek")
                         print("dojdeš k dýchánku ale v realitě jsou to bezdomovci který tě sní zaživa")
                         input("dosel jsi na konec pribehu stiskni enter")
                         break
                    elif volba == "2":
                         print("řekne ti že jsi na houbičkách ař se napiješ ze studánky a vrátí tě to do normálu")
                         print("ty ho poslechneš- vyhrál jsi")
                         input("dosel jsi na konec pribehu stiskni enter")
                         break
                    else:
                         continue
               elif volba == "2":
                    print("nedal jsi si leky a slyšel jsi mnoukání")
                    print(" našel jsi kočku")
                    print("1) dáš si jí do kapsy od mikiny")
                    print("2) uděláš si z ní jídlo")
                    volba = input("zadej jednu z možností")
                    if volba == "1":
                         print("kočka je evil larry guy")
                         print("rozškrábe tě zevnítř- prohrál jsi")
                         input("dosel jsi na konec pribehu stiskni enter")
                         break
                    elif volba == "2":
                         print("hezky jsi se napapal")
                         print("vyhrál jsi")
                    else:
                         continue

