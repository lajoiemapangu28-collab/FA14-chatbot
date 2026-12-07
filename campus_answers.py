"""Direct, sourced campus answers used before general AI retrieval."""
import re

DINING_EN = "https://www.uottawa.ca/campus-life/eat-campus/restaurants-coffee-shops-more"
DINING_FR = "https://www.uottawa.ca/vie-campus/manger-campus/restaurants-cafes-autres"
SENATE = "https://www.uottawa.ca/about-us/leadership-governance/senate/members"
COOP = "https://www.uottawa.ca/study/career-experiential-learning/coop/admission"

# The official directory supplies the locations. Labels without a room use its building.
DINING = (
    ("Tim Hortons", "tim hortons?|tim s|timmies", "CRX (100, privé Louis-Pasteur), SITE (local 1040) et UCU (niveau 0)", "CRX (100 Louis-Pasteur Private), SITE (room 1040), and UCU (level 0)"),
    ("Second Cup", "second cup", "Morisset (niveau 1) et résidence Hyman-Soloway (157, avenue Laurier)", "Morisset (level 1) and Hyman-Soloway Residence (157 Laurier Avenue)"),
    ("Starbucks", "starbucks", "Desmarais (DMS, niveau 1)", "Desmarais (DMS, level 1)"),
    ("Go Café", "go cafe", "pavillons Tabaret, Lamoureux et Fauteux", "Tabaret, Lamoureux and Fauteux"),
    ("Omni Café", "omni cafe", "Simard (local SMD 0029, entrée latérale)", "Simard (SMD 0029, side entrance)"),
    ("Première Moisson", "premiere moisson|boulangerie|bakery", "FSS (niveau 0, 120, privé University)", "FSS (level 0, 120 University Private)"),
    ("Paramount", "paramount|shawarma", "CRX (100, privé Louis-Pasteur)", "CRX (100 Louis-Pasteur Private)"),
    ("Thai Express", "thai express|thai food|manger thai", "CRX (100, privé Louis-Pasteur)", "CRX (100 Louis-Pasteur Private)"),
    ("Pizza 800°", "pizza 800|800 pizza", "SITE (local 1040)", "SITE (room 1040)"),
    ("Gabriel Pizza", "gabriel pizza", "résidence Rideau (290, rue Rideau, au niveau de la rue)", "Rideau Residence (290 Rideau Street, street level)"),
    ("Bento Sushi", "bento sushi|sushi", "UCU (niveau 0)", "UCU (level 0)"),
    ("Burrito Loco", "burrito loco|burritos?", "SITE (local 1040)", "SITE (room 1040)"),
    ("Three Brothers", "three brothers|3 brothers", "124, rue Osgoode", "124 Osgoode Street"),
    ("ChaiGuys", "chai\\s*guys|chai", "UCU (niveau 2)", "UCU (level 2)"),
    ("Nostalgica", "nostalgica", "601, rue Cumberland", "601 Cumberland Street"),
    ("Nox Eatery", "nox eatery|nox", "Complexe sportif Minto (niveau 2)", "Minto Sports Complex (level 2)"),
    ("Odelees", "odelees", "campus Lees (200, avenue Lees)", "Lees campus (200 Lees Avenue)"),
    ("Elements", "elements cafe|cafe elements|element cafe", "pavillon Roger-Guindon (451, chemin Smyth)", "Roger Guindon Hall (451 Smyth Road)"),
    ("Flour Kitchen", "flour kitchen|chinese food|cuisine chinoise", "25, privé University, au coin du privé University et de Copernicus", "25 University Private, at the corner of University Private and Copernicus"),
    ("Bac à frites", "bac a frites", "56, privé University (stationnement K)", "56 University Private (parking lot K)"),
    ("Pivik", "pivik", "UCU (niveau 0)", "UCU (level 0)"),
)

DEANS = (
    ("arts", "Arts", "Arts", "Marc Charron"),
    ("education", "Éducation", "Education", "Francis Bangou"),
    ("genie|engineering", "Génie", "Engineering", "Ghasan Doudak (intérim / acting)"),
    ("sciences de la sante|health sciences", "Sciences de la santé", "Health Sciences", "Lucie Thibault"),
    ("droit civil|civil law", "Droit civil", "Civil Law", "Sophie Thériault"),
    ("common law|droit commun", "Common Law", "Common Law", "Kristen Boon"),
    ("medecine|medicine", "Médecine", "Medicine", "Melissa Forgie"),
    ("sciences sociales|social sciences", "Sciences sociales", "Social Sciences", "Nathan Young"),
    ("sciences?", "Sciences", "Science", "Louis Barriault"),
    ("telfer|gestion|management", "Telfer", "Telfer", "Stéphane Brutus"),
)


def dining_answer(text, french, previous_answer="", previous_scope="", seen=()):
    source = DINING_FR if french else DINING_EN
    title = "Plus de restaurants et horaires" if french else "More restaurants and hours"
    directory_note = (" Tu peux consulter le répertoire pour voir d’autres restaurants et leurs horaires."
                      if french else " Check the directory for more restaurants and their hours.")
    scope = next((kind for kind, pattern in (
        ("poutine", r"poutines?"), ("pizza", r"pizza"), ("sushi", r"sushi"),
        ("shawarma", r"shawarma"), ("burrito", r"burritos?"),
        ("coffee", r"cafe|coffee|espresso|latte|cappuccino"), ("bubble tea", r"bubble tea|boba"),
    ) if re.search(r"\b(?:" + pattern + r")\b", text)), "")
    asks_link = re.search(r"\b(cliqu\w*|lien|link|click|consulter|repertoire|directory)\b", text)
    refers_to_dining = previous_answer or re.search(r"\b(restaurants?|restauration|menus?)\b", text)
    if asks_link and refers_to_dining:
        return {"text": ("Oui, clique sur « Plus de restaurants et horaires » pour voir le répertoire du campus."
                         if french else "Yes. Open More restaurants and hours to see the campus directory."),
                "source": source, "source_title": title, "dining": True,
                "dining_scope": previous_scope, "dining_seen": list(seen)}
    alternatives = bool(re.search(
        r"\b(?:c est tout|que ca|il y en a d autres|y en a t il d autres|y en a d autres|yen a d autres|d autres restaurants?|"
        r"autre chose|autres options|un autre restaurant|plus de restaurants?|est ce qu il y en a d autres|"
        r"is that all|are there any others|other restaurants?|other options|anything else|more options)\b", text
    ))
    effective_scope = scope or (previous_scope if alternatives else "")
    if alternatives and previous_answer and effective_scope in {"poutine","sushi","shawarma","burrito","bubble tea"} and effective_scope == previous_scope:
        return {"text": ("Je n’ai pas d’autre adresse confirmée sur le campus pour ce plat. Le répertoire te permet de vérifier les menus."
                         if french else "I don’t have another confirmed campus location for that item. You can check the menus in the directory."),
                "source": source, "source_title": title, "dining": True,
                "dining_scope": effective_scope, "dining_seen": list(seen)}

    if re.search(r"\b(hors campus|en dehors du campus|off campus|centre ville|downtown)\b", text):
        return None
    if re.search(r"\b(poutine|poutines)\b", text):
        return {
            "text": ("Pour une poutine, essaie Le Bac à frites, au 56, privé University, dans le stationnement K. Consulte le répertoire pour les horaires et les autres options."
                     if french else "For poutine, try Le Bac à frites at 56 University Private, in parking lot K. The campus directory has its hours and other options."),
            "source": DINING_FR if french else DINING_EN,
            "source_title": "Restaurants et horaires" if french else "Restaurants and hours",
            "related": [{"title":"Menu du Bac à frites" if french else "Le Bac à frites menu","url":"https://www.ubereats.com/ca-fr/store/le-bac-a-frites/ZvRqauOfVdi4jA6CHkRx-Q"}],
            "dining":True, "dining_scope":"poutine", "dining_seen":["Bac à frites"],
        }
    named = [item for item in DINING if re.search(r"\b(?:" + item[1] + r")\b", text)]
    if not named and effective_scope == "coffee":
        named = [DINING[i] for i in (1, 2, 0)]
    if not named and effective_scope == "pizza":
        named = [DINING[i] for i in (8, 9)]
    if not named and alternatives and refers_to_dining:
        pool = [DINING[i] for i in (12, 15, 18, 19, 7, 14, 6, 10, 8, 11)]
        named = pool
    if alternatives and refers_to_dining and named and (not scope or scope == previous_scope):
        named = [item for item in named if item[0] not in seen and item[0].casefold() not in previous_answer.casefold()]
        if not named:
            return {"text": ("J’ai donné toutes les options que je peux confirmer pour cette demande. Tu peux consulter le répertoire complet."
                             if french else "I’ve shared all the options I can confirm for that request. You can check the full directory."),
                    "source": source, "source_title": title, "dining": True,
                    "dining_scope": effective_scope, "dining_seen": list(seen)}
    if not named and re.search(
        r"\b(?:(?:manger|commander|trouver) (?:une?|du|des|de la|de l) (?!restaurants?|plats?|repas|endroit|bon resto)\w+|"
        r"(?:craving|want to eat|want to order|where can i (?:get|find)) (?:some |a |an )?(?!a restaurant|food\b|something\b)\w+)",
        text,
    ) and re.search(r"\b(manger|commander|craving|want to|campus|universite|university)\b",text):
        return {"text": ("Je ne peux pas confirmer quel restaurant du campus sert ce plat. Le répertoire peut t’aider à vérifier les menus."
                         if french else "I couldn’t confirm which campus restaurant serves that dish. Check the directory for menus."),
                "source": DINING_FR if french else DINING_EN, "dining":True}
    if not named and re.search(r"\b(restaurants?|restauration|ou .{0,40}manger|where .{0,35}(?:eat|get food|find food))\b", text):
        named = [DINING[i] for i in (6, 10, 8, 11)]
    if not named:
        return None
    if len(named) == 1 and named[0][0] == "Tim Hortons":
        reply = ("uOttawa indique trois Tim Hortons : au CRX, à SITE (local 1040) et à l’UCU (niveau 0)."
                 if french else "uOttawa lists three Tim Hortons: at CRX, SITE (room 1040), and UCU (level 0).")
    else:
        reply = (". ".join(f"{name} : {location_fr if french else location_en}" for name, _, location_fr, location_en in named[:4]) + ".")
    if alternatives:
        reply = ("Oui, il y a d’autres options. " if french else "Yes, there are other options. ") + reply
    offered = [item[0] for item in named[:4]]
    return {"text": reply + directory_note, "source": source, "dining": True, "source_title": title,
            "dining_scope": effective_scope,
            "dining_seen": list(dict.fromkeys([*(seen if alternatives and effective_scope == previous_scope else []), *offered]))}


def verified_campus_answer(text, lang, previous_dining="", dining_scope="", dining_seen=()):
    fr = lang == "fr"
    dining = dining_answer(text, fr, previous_dining, dining_scope, dining_seen)
    if dining:
        return dining
    reply = source = destination = None
    if re.search(r"\b(recteur|rectrice|president|presidente|vice chancelier|vice chanceliere|vice chancellor)\b", text) and not re.search(r"\b(canada|united states|etats unis|france|congo)\b", text):
        reply = ("Marie-Eve Sylvestre est rectrice et vice-chancelière de l’Université d’Ottawa. Elle dirige la mission universitaire et l’administration générale, et préside le Sénat."
                 if fr else "Marie-Eve Sylvestre is uOttawa’s President and Vice-Chancellor. She leads its academic mission and general administration and chairs the Senate.")
        source = "https://www.uottawa.ca/about-us/president/about-office-president"
    elif re.search(r"\b(doyen|doyenne|doyens|doyennes|dean|deans)\b", text):
        matches = [row for row in DEANS if re.search(r"\b(?:" + row[0] + r")\b", text)]
        if re.search(r"\b(sciences de la sante|sciences sociales)\b", text):
            matches = [row for row in matches if row[0] != "sciences?"]
        if not matches and re.search(r"\b(droit|law)\b", text):
            matches = [DEANS[4], DEANS[5]]
        if len(matches) == 1:
            _, name_fr, name_en, person = matches[0]
            reply = f"{name_fr if fr else name_en} : {person}."
        elif matches or re.search(r"\b(chaque|tous|toutes|all|each|deans|doyens|doyennes)\b", text):
            reply = ". ".join(f"{row[1 if fr else 2]} : {row[3]}" for row in (matches or DEANS)) + "."
        else:
            reply = "De quelle faculté veux-tu connaître le doyen ou la doyenne ?" if fr else "Which faculty’s dean are you looking for?"
        source = SENATE
    elif re.search(r"\b(combien de facultes|nombre de facultes|how many faculties|number of faculties)\b", text):
        reply = "L’Université d’Ottawa compte 10 facultés, selon son site officiel." if fr else "The University of Ottawa reports 10 faculties."
        source = "https://www.uottawa.ca/research-innovation/research-faculties"
    elif re.search(r"\b(fondee?|fondation|founded|established|cree[e]?|quand a ete creee|qui a fonde)\b", text) and re.search(r"\b(universite|university|uottawa|bytown)\b", text):
        reply = ("L’Université d’Ottawa remonte à 1848. Mgr Joseph-Bruno Guigues et les Oblats de Marie-Immaculée ont fondé le Collège de Bytown, un collège catholique bilingue. Il a obtenu le statut d’université en 1866."
                 if fr else "uOttawa began in 1848 as the bilingual Catholic College of Bytown, founded by the Oblates of Mary Immaculate under Bishop Joseph-Bruno Guigues. It gained university status in 1866.")
        source = "https://www.uottawa.ca/about-us/administration-services/information-archives-management-service/history-uottawa"
    elif re.search(r"\btelfer\b", text) and not re.search(r"\b(co op|coop)\b", text):
        reply = ("L’École de gestion Telfer se trouve au pavillon Desmarais, au 55, avenue Laurier Est."
                 if fr else "The Telfer School of Management is in the Desmarais Building, at 55 Laurier Avenue East.")
        source = "https://telfer.uottawa.ca/" + ("fr" if fr else "en") + "/contact/"
        destination = "desmarais-hall"
    elif re.search(r"\b(co op|coop|regime cooperatif|cooperative education)\b", text):
        reply = ("Le régime COOP alterne études et stages rémunérés liés à ton programme. Si tu es déjà en première année, présente ta demande dans uoZone et vérifie les critères et l’échéance de ton programme. Si tu demandes encore l’admission à uOttawa, tu peux sélectionner l’option COOP dans plusieurs programmes."
                 if fr else "Co-op alternates study terms with paid work terms in your field. If you’re already in first year, apply in uoZone and check your program’s eligibility and deadline. If you’re still applying to uOttawa, many programs let you request co-op at admission.")
        source = COOP
    elif re.search(r"\b(gratuiterie|free store)\b", text):
        reply = ("La Gratuiterie se trouve au pavillon Montpetit, local 142. Apporte ta carte uOttawa."
                 if fr else "The Free Store is in Montpetit Hall, room 142. Bring your uOttawa ID.")
        source = "https://thesustainabilitree.blogspot.com/2026/08/a-new-free-store-is-taking-shape.html"
        destination = "montpetit-hall-mnt"
    elif re.search(r"\b(banque alimentaire|food bank)\b", text):
        reply = ("La banque alimentaire du SÉUO se trouve au Centre universitaire, local UCU 0022, au 85, privé University."
                 if fr else "The UOSU Food Bank is at the University Centre, room UCU 0022, at 85 University Private.")
        source = "https://www.seuo-uosu.com/services/food-bank"
        destination = "ucu"
    if reply:
        return {"text":reply,"source":source,"map_destination":destination}
    return None
