#!/usr/bin/env python3
"""Baut die zwei Übungspakete für die Deutscharbeit am 11.12.2026 (Klasse 3).

Aufruf: python3 pakete/bauen/deutsch_ka_2026_12_11.py
Ergebnis: pakete/deutsch-klassenarbeit-2026-12-11-alles.json (alles üben)
          pakete/deutsch-klassenarbeit-2026-12-11-probe.json (kurze Probe wie eine Klassenarbeit)

Alle Aufgaben haben genau eine richtige Antwort, weil die App getippte Antworten genau vergleicht
(Groß und Klein zählt). Es kommen nur die Arten "text" und "zahl" vor, die laufen in jeder App-Version.
"""
import json
import os

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.dirname(HIER)


def t(frage, rechnung, antwort, hinweis="", erklaerung=""):
    a = {"art": "text", "frage": frage, "rechnung": rechnung, "antwort": antwort}
    if hinweis:
        a["hinweis"] = hinweis
    # Ohne eigene Erklärung zeigt die App von selbst die richtige Antwort. Das hält das Paket klein
    # genug für die Familie (höchstens 80000 Zeichen).
    if erklaerung and erklaerung != antwort:
        a["erklaerung"] = erklaerung
    return a


def z(frage, rechnung, antwort, hinweis="", erklaerung=""):
    a = {"art": "zahl", "frage": frage, "rechnung": rechnung, "antwort": str(antwort)}
    if hinweis:
        a["hinweis"] = hinweis
    a["erklaerung"] = erklaerung or str(antwort)
    return a


def uebung(titel, gruppe, symbol, aufgaben, tipp=""):
    u = {"titel": titel, "gruppe": gruppe, "symbol": symbol}
    if tipp:
        u["tipp"] = tipp
    u["aufgaben"] = aufgaben
    return u


# ------------------------------------------------------------------ Lernwörter 2

LW2 = "Lernwörter 2: In der Natur"
LW2_NOMEN = [("der", "Gruß", "Gru_"), ("der", "Strauß", "Strau_"), ("der", "Spaß", "Spa_"), ("das", "Gras", "Gra_"),
             ("der", "Fuß", "Fu_"), ("der", "Spieß", "Spie_"), ("der", "Kloß", "Klo_"), ("das", "Floß", "Flo_"),
             ("die", "Maus", "Mau_"), ("die", "Gans", "Gan_")]
LW2_VERBEN = [("beißt", "bei_t", "beißen"), ("heißt", "hei_t", "heißen"), ("gießt", "gie_t", "gießen"),
              ("fließt", "flie_t", "fließen"), ("liest", "lie_t", "lesen"), ("genießt", "genie_t", "genießen"),
              ("schmeißt", "schmei_t", "schmeißen"), ("schließt", "schlie_t", "schließen"), ("rast", "ra_t", "rasen"),
              ("löst", "lö_t", "lösen")]

lw2_luecke = [t("s oder ß? Schreibe das Lernwort mit Begleiter.", f"{b} {l}", f"{b} {w}",
                "Sprich das Wort in der Mehrzahl. Hörst du ein weiches s, dann schreibe s.", f"{b} {w}")
              for b, w, l in LW2_NOMEN]
lw2_luecke += [t("s oder ß? Schreibe das Lernwort.", l, w, f"Denke an die Grundform: {g}", f"{w}, Grundform {g}")
               for w, l, g in LW2_VERBEN]

lw2_satz = [
    t("Welches Lernwort fehlt? Schreibe es.", "Ich schreibe Oma eine Karte mit einem lieben ___.", "Gruß", "Es beginnt mit Gr.", "Gruß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Mama bekommt einen bunten ___ Blumen.", "Strauß", "Es beginnt mit Str.", "Strauß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Das Spiel macht uns viel ___.", "Spaß", "Es beginnt mit Sp.", "Spaß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Die Kuh frisst grünes ___.", "Gras", "Es beginnt mit Gr.", "Gras"),
    t("Welches Lernwort fehlt? Schreibe es.", "Der Schuh passt nicht an meinen ___.", "Fuß", "Es beginnt mit F.", "Fuß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Der Hund ___ in den Knochen.", "beißt", "Grundform: beißen", "Der Hund beißt in den Knochen."),
    t("Welches Lernwort fehlt? Schreibe es.", "Mein Bruder ___ Emil.", "heißt", "Grundform: heißen", "Mein Bruder heißt Emil."),
    t("Welches Lernwort fehlt? Schreibe es.", "Opa ___ die Blumen mit der Kanne.", "gießt", "Grundform: gießen", "Opa gießt die Blumen."),
    t("Welches Lernwort fehlt? Schreibe es.", "Der Bach ___ durch den Wald.", "fließt", "Grundform: fließen", "Der Bach fließt durch den Wald."),
    t("Welches Lernwort fehlt? Schreibe es.", "Lea ___ ein spannendes Buch.", "liest", "Grundform: lesen", "Lea liest ein Buch."),
    t("Welches Lernwort fehlt? Schreibe es.", "Wir braten das Fleisch am ___ über dem Feuer.", "Spieß", "Es beginnt mit Sp.", "Spieß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Zum Braten gibt es einen runden ___ aus Kartoffeln.", "Kloß", "Es beginnt mit Kl.", "Kloß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Wir fahren mit einem ___ aus Holz über den See.", "Floß", "Es beginnt mit Fl.", "Floß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Die Katze jagt eine kleine graue ___.", "Maus", "Es beginnt mit M.", "Maus"),
    t("Welches Lernwort fehlt? Schreibe es.", "Auf der Wiese schnattert eine weiße ___.", "Gans", "Es beginnt mit G.", "Gans"),
    t("Welches Lernwort fehlt? Schreibe es.", "Oma ___ die warme Sonne im Garten.", "genießt", "Grundform: genießen", "Oma genießt die Sonne."),
    t("Welches Lernwort fehlt? Schreibe es.", "Tom ___ den Ball weit über den Zaun.", "schmeißt", "Grundform: schmeißen", "Tom schmeißt den Ball."),
    t("Welches Lernwort fehlt? Schreibe es.", "Papa ___ am Abend die Tür ab.", "schließt", "Grundform: schließen", "Papa schließt die Tür ab."),
    t("Welches Lernwort fehlt? Schreibe es.", "Das Auto ___ viel zu schnell um die Ecke.", "rast", "Grundform: rasen", "Das Auto rast um die Ecke."),
    t("Welches Lernwort fehlt? Schreibe es.", "Mia ___ das schwere Rätsel.", "löst", "Grundform: lösen", "Mia löst das Rätsel."),
]

lw2_mehrzahl = [t("Schreibe die Mehrzahl. So hörst du, ob s oder ß richtig ist.", f"{b} {w}", m,
                  "Viele ...", f"{b} {w}, die {m}")
                for b, w, m in [("der", "Gruß", "Grüße"), ("der", "Strauß", "Sträuße"), ("der", "Spaß", "Späße"),
                                ("das", "Gras", "Gräser"), ("der", "Fuß", "Füße"), ("der", "Spieß", "Spieße"),
                                ("der", "Kloß", "Klöße"), ("das", "Floß", "Flöße"), ("die", "Maus", "Mäuse"),
                                ("die", "Gans", "Gänse")]]

lw2_grundform = [t("Schreibe die Grundform des Verbs.", f"er {w}", g, "wir ...", f"er {w}, wir {g}")
                 for w, g in [("beißt", "beißen"), ("heißt", "heißen"), ("gießt", "gießen"), ("fließt", "fließen"),
                              ("liest", "lesen"), ("genießt", "genießen"), ("schmeißt", "schmeißen"),
                              ("schließt", "schließen"), ("rast", "rasen"), ("löst", "lösen")]]

# ------------------------------------------------------------------ Lernwörter 3

LW3 = "Lernwörter 3: Gemeinsam leben"
LW3_NOMEN = [("der", "Zahn", "Za_n"), ("die", "Höhle", "Hö_le"), ("die", "Zahl", "Za_l"), ("das", "Ohr", "O_r"),
             ("das", "Jahr", "Ja_r"), ("die", "Uhr", "U_r"), ("der", "Föhn", "Fö_n"), ("der", "Kloß", "Klo_"),
             ("der", "Bohrer", "Bo_rer"), ("die", "Sahne", "Sa_ne"), ("das", "Mehl", "Me_l"), ("die", "Bohne", "Bo_ne")]
LW3_REST = [("fahren", "fa_ren"), ("fühlen", "fü_len"), ("rühren", "rü_ren"), ("wohnen", "wo_nen"), ("zehn", "ze_n"),
            ("kühl", "kü_l"), ("wühlen", "wü_len"), ("ohne", "o_ne"), ("nehmen", "ne_men")]

lw3_luecke = [t("Ein Buchstabe fehlt. Schreibe das Lernwort mit Begleiter.", f"{b} {l}", f"{b} {w}",
                "Der Selbstlaut klingt lang." if w != "Kloß" else "s oder ß?", f"{b} {w}")
              for b, w, l in LW3_NOMEN]
lw3_luecke += [t("Ein Buchstabe fehlt. Schreibe das Lernwort.", l, w, "Der Selbstlaut klingt lang.", w)
               for w, l in LW3_REST]

lw3_satz = [
    t("Welches Lernwort fehlt? Schreibe es.", "Mir wackelt vorne ein ___.", "Zahn", "Es beginnt mit Z.", "Zahn"),
    t("Welches Lernwort fehlt? Schreibe es.", "Der Bär schläft im Winter in seiner ___.", "Höhle", "Es beginnt mit H.", "Höhle"),
    t("Welches Lernwort fehlt? Schreibe es.", "Die Sieben ist meine liebste ___.", "Zahl", "Es beginnt mit Z.", "Zahl"),
    t("Welches Lernwort fehlt? Schreibe es.", "Oma flüstert mir etwas ins ___.", "Ohr", "Es beginnt mit O.", "Ohr"),
    t("Welches Lernwort fehlt? Schreibe es.", "Zwölf Monate sind ein ___.", "Jahr", "Es beginnt mit J.", "Jahr"),
    t("Welches Lernwort fehlt? Schreibe es.", "Wie spät ist es? Schau auf die ___.", "Uhr", "Es beginnt mit U.", "Uhr"),
    t("Welches Lernwort fehlt? Schreibe es.", "Wir ___ mit dem Bus zur Schule.", "fahren", "Es beginnt mit f.", "Wir fahren mit dem Bus."),
    t("Welches Lernwort fehlt? Schreibe es.", "Meine Hände ___ den weichen Stoff.", "fühlen", "Es beginnt mit f.", "Meine Hände fühlen den Stoff."),
    t("Welches Lernwort fehlt? Schreibe es.", "Wir ___ den Teig mit dem Löffel um.", "rühren", "Es beginnt mit r.", "Wir rühren den Teig um."),
    t("Welches Lernwort fehlt? Schreibe es.", "Meine Großeltern ___ in einem kleinen Dorf.", "wohnen", "Es beginnt mit w.", "Sie wohnen in einem Dorf."),
    t("Welches Lernwort fehlt? Schreibe es.", "Nach dem Duschen trockne ich die Haare mit dem ___.", "Föhn", "Es beginnt mit F.", "Föhn"),
    t("Welches Lernwort fehlt? Schreibe es.", "Auf meinem Teller liegt ein dicker ___ mit Soße.", "Kloß", "Es beginnt mit Kl.", "Kloß"),
    t("Welches Lernwort fehlt? Schreibe es.", "Papa macht mit dem ___ ein Loch in die Wand.", "Bohrer", "Es beginnt mit B.", "Bohrer"),
    t("Welches Lernwort fehlt? Schreibe es.", "Auf den Kuchen kommt süße ___.", "Sahne", "Es beginnt mit S.", "Sahne"),
    t("Welches Lernwort fehlt? Schreibe es.", "Für das Brot braucht der Bäcker viel ___.", "Mehl", "Es beginnt mit M.", "Mehl"),
    t("Welches Lernwort fehlt? Schreibe es.", "Im Garten wächst eine grüne ___ an der Stange.", "Bohne", "Es beginnt mit B.", "Bohne"),
    t("Welches Lernwort fehlt? Schreibe es als Wort.", "Neun und eins sind ___.", "zehn", "Schreibe die Zahl als Wort.", "zehn"),
    t("Welches Lernwort fehlt? Schreibe es.", "Im Keller ist es dunkel und ___.", "kühl", "Es ist das Gegenteil von warm.", "kühl"),
    t("Welches Lernwort fehlt? Schreibe es.", "Die Schweine ___ mit der Nase im Schlamm.", "wühlen", "Es beginnt mit w.", "Die Schweine wühlen im Schlamm."),
    t("Welches Lernwort fehlt? Schreibe es.", "Bei Regen gehe ich nie ___ Jacke aus dem Haus.", "ohne", "Es ist das Gegenteil von mit.", "ohne"),
    t("Welches Lernwort fehlt? Schreibe es.", "Wir ___ uns jeder einen Apfel aus dem Korb.", "nehmen", "Es beginnt mit n.", "Wir nehmen uns einen Apfel."),
]

lw3_mehrzahl = [t("Schreibe die Mehrzahl. Das h bleibt.", f"{b} {w}", m, "Viele ...", f"{b} {w}, die {m}")
                for b, w, m in [("der", "Zahn", "Zähne"), ("die", "Höhle", "Höhlen"), ("die", "Zahl", "Zahlen"),
                                ("das", "Ohr", "Ohren"), ("das", "Jahr", "Jahre"), ("die", "Uhr", "Uhren"),
                                ("der", "Föhn", "Föhne"), ("der", "Kloß", "Klöße"), ("die", "Bohne", "Bohnen")]]

lw3_form = [
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Er ___ mit dem Rad. (fahren)", "fährt", "Aus a wird ä.", "Er fährt mit dem Rad."),
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Du ___ mit dem Roller. (fahren)", "fährst", "Aus a wird ä.", "Du fährst mit dem Roller."),
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Sie ___ sich heute müde. (fühlen)", "fühlt", "", "Sie fühlt sich müde."),
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Ich ___ die Suppe um. (rühren)", "rühre", "", "Ich rühre die Suppe um."),
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Mein Freund ___ nebenan. (wohnen)", "wohnt", "", "Mein Freund wohnt nebenan."),
    t("Setze das Verb in der richtigen Form ein. Das h bleibt.", "Der Maulwurf ___ in der Erde. (wühlen)", "wühlt", "", "Der Maulwurf wühlt in der Erde."),
    t("Setze das Verb in der richtigen Form ein.", "Er ___ sich ein Brot. (nehmen)", "nimmt", "Hier ändert sich viel: aus eh wird i mit mm.", "Er nimmt sich ein Brot."),
    t("Setze das Verb in der richtigen Form ein.", "Du ___ dir einen Apfel. (nehmen)", "nimmst", "Hier ändert sich viel: aus eh wird i mit mm.", "Du nimmst dir einen Apfel."),
]

# ------------------------------------------------------------------ Dehnungs-h

DH = "Wörter mit Dehnungs-h"
dh_familie = [t("Ein Wort gehört nicht zur Wortfamilie. Schreibe es auf.", r, a, "Suche den gleichen Wortstamm.", e)
              for r, a, e in [
                  ("kühl, Kühlschrank, Kuh, verkühlt", "Kuh", "Wortstamm kühl. Kuh gehört nicht dazu."),
                  ("Zahl, bezahlt, zahm, verzählen", "zahm", "Wortstamm zahl. zahm gehört nicht dazu."),
                  ("Fehler, gefehlt, Fehltage, Feld", "Feld", "Wortstamm fehl. Feld gehört nicht dazu."),
                  ("Lehrer, belehrt, leer, Lehre", "leer", "Wortstamm lehr. leer gehört nicht dazu."),
                  ("dehnen, dehnbar, denken, gedehnt", "denken", "Wortstamm dehn. denken gehört nicht dazu."),
                  ("Rahmen, eingerahmt, Rasen, Bilderrahmen", "Rasen", "Wortstamm rahm. Rasen gehört nicht dazu."),
                  ("fahren, Fahrrad, Farbe, Fahrer", "Farbe", "Wortstamm fahr. Farbe gehört nicht dazu."),
                  ("wohnen, Wohnung, Woche, bewohnt", "Woche", "Wortstamm wohn. Woche gehört nicht dazu."),
              ]]

dh_stamm = [t("Welcher Wortstamm steckt in allen drei Wörtern? Schreibe ihn klein.", r, a,
              "Der Wortstamm ist der Teil, der gleich bleibt.", a)
            for r, a in [("kühl, eisgekühlt, Kühlhaus", "kühl"), ("Zahl, gezählt, bezahlt", "zahl"),
                         ("Fehler, gefehlt, verfehlen", "fehl"), ("Lehrer, Lehrerin, belehrt", "lehr"),
                         ("dehnen, dehnbar, gedehnt", "dehn"), ("eingerahmt, umrahmen, Holzrahmen", "rahm")]]

dh_satz = [t("In dem Satz steht ein Wort mit Dehnungs-h. Schreibe es auf.", r, a,
             "Das h steht nach einem langen Selbstlaut und vor l, m, n oder r.", a)
           for r, a in [("Der Rahmen ist aus Holz.", "Rahmen"), ("Mia fährt mit dem Rad.", "fährt"),
                        ("Auf der Straße lauern viele Gefahren.", "Gefahren"), ("Das war ein gutes Gefühl.", "Gefühl"),
                        ("Vorne am Rad leuchtet ein Strahler.", "Strahler"), ("Der Zug kommt sowohl am Montag als auch am Samstag.", "sowohl"),
                        ("Ich kenne alle Verkehrsregeln.", "Verkehrsregeln"), ("Die Milch ist im Kühlschrank.", "Kühlschrank"),
                        ("Tim hat zwei Fehltage.", "Fehltage"), ("Das Gummi ist dehnbar.", "dehnbar")]]

dh_silben = [t("Trenne das Wort nach Silben. Schreibe so: ge-hen", w, s, "Klatsche das Wort. Das h gehört zur zweiten Silbe.", s)
             for w, s in [("Schuhe", "Schu-he"), ("Kühe", "Kü-he"), ("drehen", "dre-hen"), ("stehen", "ste-hen"),
                          ("Mühe", "Mü-he"), ("Ruhe", "Ru-he"), ("Nähe", "Nä-he"), ("sehen", "se-hen"),
                          ("Rehe", "Re-he"), ("Zehen", "Ze-hen"), ("flehen", "fle-hen"), ("ziehen", "zie-hen"),
                          ("wehen", "we-hen"), ("drohen", "dro-hen")]]

# ------------------------------------------------------------------ Adjektive mit ig und lich

ADJ = "Adjektive mit ig und lich"
adj_bilden = [t("Bilde aus dem Nomen ein Adjektiv mit ig oder lich. Schreibe es klein.", f"{b} {n}", a, h, f"{b} {n}, {a}")
              for b, n, a, h in [
                  ("der", "Freund", "freundlich", "Endung lich"), ("der", "Durst", "durstig", "Endung ig"),
                  ("der", "Schmutz", "schmutzig", "Endung ig"), ("das", "Herz", "herzlich", "Endung lich"),
                  ("das", "Grün", "grünlich", "Endung lich"), ("der", "Speck", "speckig", "Endung ig"),
                  ("das", "Glück", "glücklich", "Endung lich"), ("der", "Witz", "witzig", "Endung ig"),
                  ("die", "Schuld", "schuldig", "Endung ig"), ("der", "Sport", "sportlich", "Endung lich"),
                  ("der", "Ärger", "ärgerlich", "Endung lich"), ("der", "Mut", "mutig", "Endung ig"),
                  ("der", "Biss", "bissig", "Endung ig"), ("das", "Kind", "kindlich", "Endung lich"),
                  ("der", "Dreck", "dreckig", "Endung ig"), ("der", "Wind", "windig", "Endung ig"),
                  ("der", "Herbst", "herbstlich", "Endung lich"), ("die", "Angst", "ängstlich", "Endung lich, aus A wird ä"),
                  ("der", "Punkt", "pünktlich", "Endung lich, aus u wird ü"), ("die", "Ecke", "eckig", "Endung ig, das e fällt weg"),
                  ("die", "Kraft", "kräftig", "Endung ig, aus a wird ä"), ("die", "Langeweile", "langweilig", "Endung ig, zwei e fallen weg"),
                  ("die", "Sonne", "sonnig", "Endung ig, das e fällt weg"), ("die", "Gefahr", "gefährlich", "Endung lich, aus a wird ä"),
                  ("die", "Macht", "mächtig", "Endung ig, aus a wird ä"),
              ]]

adj_endung = [t("ig oder lich? Schreibe das ganze Adjektiv.", f"{s}___", a,
                "Verlängere das Wort: ein ...er Tag. Dann hörst du g oder ch.", a)
              for s, a in [("sprach", "sprachlich"), ("ängst", "ängstlich"), ("kräft", "kräftig"), ("schwier", "schwierig"),
                           ("schreck", "schrecklich"), ("kuschel", "kuschelig"), ("biss", "bissig"),
                           ("abenteuer", "abenteuerlich"), ("traur", "traurig"), ("ärger", "ärgerlich"),
                           ("lust", "lustig"), ("unheim", "unheimlich"), ("fröh", "fröhlich"), ("leser", "leserlich")]]

adj_nomen = [t("Welches Nomen steckt in dem Adjektiv? Schreibe es mit Begleiter.", a, n,
               "Suche den Wortstamm. Nomen schreibt man groß.", f"{a}, {n}")
             for a, n in [("gefährlich", "die Gefahr"), ("sonnig", "die Sonne"), ("mächtig", "die Macht"),
                          ("pünktlich", "der Punkt"), ("glücklich", "das Glück"), ("witzig", "der Witz"),
                          ("ängstlich", "die Angst"), ("kräftig", "die Kraft"), ("freundlich", "der Freund"),
                          ("windig", "der Wind")]]

# ------------------------------------------------------------------ Nomen

NOM = "Nomen"
nom_abstrakt = [t("Welches Nomen im Satz ist ein Gefühl oder ein Gedanke? Schreibe es auf.", r, a,
                  "Das Nomen kannst du nicht anfassen.", a)
                for r, a in [("Mina hat große Wut im Bauch.", "Wut"), ("Der Junge schreit voller Zorn.", "Zorn"),
                             ("Papa hat heute gute Laune.", "Laune"), ("Lisa hat Ärger mit ihrer Schwester.", "Ärger"),
                             ("Ben hat keine Lust auf das Spiel.", "Lust"), ("Meine Freundin hat eine tolle Idee.", "Idee"),
                             ("Der Hund hat Angst vor dem Gewitter.", "Angst"), ("Das Kind braucht Mut auf dem Sprungbrett.", "Mut"),
                             ("Oma strahlt vor Freude über den Brief.", "Freude"), ("Im Auto bekommt Tim Langeweile.", "Langeweile"),
                             ("Nach dem Sport hat Ole großen Durst.", "Durst"), ("Alle Menschen wünschen sich Frieden.", "Frieden")]]

nom_gross = [t("Ein Nomen ist falsch klein geschrieben. Schreibe es richtig.", r, a,
               "Nomen für Gefühle und Gedanken schreibt man groß.", a)
             for r, a in [("Tim hat großen hunger.", "Hunger"), ("Das Fest macht allen spaß.", "Spaß"),
                          ("Ich habe vor der Arbeit keine angst.", "Angst"), ("Zum Geburtstag wünsche ich dir viel glück.", "Glück"),
                          ("In der Nacht hatte Lena einen albtraum.", "Albtraum"), ("Vom Lärm bekommt Mama kopfschmerzen.", "Kopfschmerzen"),
                          ("Wir brauchen frische luft im Zimmer.", "Luft"), ("Mit viel mut klettert Ali auf den Baum.", "Mut"),
                          ("Das war eine schöne überraschung.", "Überraschung"), ("So eine gemeinheit!", "Gemeinheit")]]

nom_heitkeit = [t("Bilde aus dem Adjektiv ein Nomen mit heit oder keit. Schreibe es mit Begleiter.", a, n, h, f"{a}, {n}")
                for a, n, h in [
                    ("sauber", "die Sauberkeit", "Endung keit"), ("ehrlich", "die Ehrlichkeit", "Nach lich kommt keit."),
                    ("frei", "die Freiheit", "Endung heit"), ("unsicher", "die Unsicherheit", "Endung heit"),
                    ("krank", "die Krankheit", "Endung heit"), ("dankbar", "die Dankbarkeit", "Nach bar kommt keit."),
                    ("sicher", "die Sicherheit", "Endung heit"), ("schwierig", "die Schwierigkeit", "Nach ig kommt keit."),
                    ("dumm", "die Dummheit", "Endung heit"), ("fröhlich", "die Fröhlichkeit", "Nach lich kommt keit."),
                    ("dunkel", "die Dunkelheit", "Endung heit"), ("müde", "die Müdigkeit", "Das e fällt weg, dann kommt igkeit."),
                    ("schnell", "die Schnelligkeit", "Hier kommt igkeit."), ("klein", "die Kleinigkeit", "Hier kommt igkeit."),
                ]]

nom_ung_verb = [t("Aus welchem Verb ist das Nomen gebildet? Schreibe die Grundform klein.", n, v,
                  "Nimm ung weg und hänge en an.", f"{n}, {v}")
                for n, v in [("die Einladung", "einladen"), ("die Überraschung", "überraschen"), ("die Rechnung", "rechnen"),
                             ("die Enttäuschung", "enttäuschen"), ("die Wohnung", "wohnen"), ("die Zeichnung", "zeichnen"),
                             ("die Übung", "üben"), ("die Lösung", "lösen")]]

nom_ung = [t("Bilde aus dem Verb ein Nomen mit ung. Schreibe es mit Begleiter.", v, n,
             "Nomen mit ung haben den Begleiter die.", f"{v}, {n}")
           for v, n in [("einladen", "die Einladung"), ("überraschen", "die Überraschung"), ("enttäuschen", "die Enttäuschung"),
                        ("wohnen", "die Wohnung"), ("üben", "die Übung"), ("lösen", "die Lösung"),
                        ("erzählen", "die Erzählung"), ("wandern", "die Wanderung")]]

nom_baustein = [t("Welcher Wortbaustein steht am Ende des Nomens? Schreibe ihn auf.", n, b,
                  "heit, keit oder ung", f"{n}: {b}")
                for n, b in [("Sauberkeit", "keit"), ("Freiheit", "heit"), ("Einladung", "ung"), ("Ehrlichkeit", "keit"),
                             ("Krankheit", "heit"), ("Rechnung", "ung"), ("Dunkelheit", "heit"), ("Überraschung", "ung")]]

# ------------------------------------------------------------------ Verben

VERB = "Verben"
verb_person = [t("Setze das Verb in der richtigen Personalform ein.", r, a, h, e)
               for r, a, h, e in [
                   ("Ich ___ ein Bilderbuch. (suchen)", "suche", "ich: Endung e", "Ich suche ein Bilderbuch."),
                   ("Du ___ das Wörterbuch. (suchen)", "suchst", "du: Endung st", "Du suchst das Wörterbuch."),
                   ("Er ___ einen lustigen Comic. (suchen)", "sucht", "er, sie, es: Endung t", "Er sucht einen Comic."),
                   ("Wir ___ einen Platz. (suchen)", "suchen", "wir: Endung en", "Wir suchen einen Platz."),
                   ("Ihr ___ im Internet. (suchen)", "sucht", "ihr: Endung t", "Ihr sucht im Internet."),
                   ("Die Kinder ___ im Buch. (suchen)", "suchen", "sie (viele): Endung en", "Die Kinder suchen im Buch."),
                   ("Die Zwerge ___ in einer Höhle. (hausen)", "hausen", "sie (viele): Endung en", "Die Zwerge hausen in einer Höhle."),
                   ("Der Frosch ___ am Teich. (leben)", "lebt", "er, sie, es: Endung t", "Der Frosch lebt am Teich."),
                   ("Oma ___ selten. (schimpfen)", "schimpft", "er, sie, es: Endung t", "Oma schimpft selten."),
                   ("Du ___ sehr laut. (lachen)", "lachst", "du: Endung st", "Du lachst sehr laut."),
                   ("Ich ___ ein Bild. (malen)", "male", "ich: Endung e", "Ich male ein Bild."),
                   ("Ihr ___ im Garten. (spielen)", "spielt", "ihr: Endung t", "Ihr spielt im Garten."),
                   ("Heute ___ etwas Lustiges. (passieren)", "passiert", "er, sie, es: Endung t", "Heute passiert etwas Lustiges."),
                   ("Wir ___ ein Lied. (singen)", "singen", "wir: Endung en", "Wir singen ein Lied."),
               ]]

verb_stamm = [t("Schreibe den Wortstamm des Verbs. Lass die Endung weg.", v, s, "Nimm en weg.", f"{v}: {s}")
              for v, s in [("suchen", "such"), ("leben", "leb"), ("schimpfen", "schimpf"), ("hausen", "haus"),
                           ("lachen", "lach"), ("malen", "mal"), ("spielen", "spiel"), ("singen", "sing")]]

verb_unreg = [t("Achtung, das Verb ändert sich. Setze die richtige Form ein.", r, a, h, e)
              for r, a, h, e in [
                  ("Er ___ ein Buch. (lesen)", "liest", "Aus e wird ie.", "Er liest ein Buch."),
                  ("Du ___ die Zeitung. (lesen)", "liest", "Aus e wird ie.", "Du liest die Zeitung."),
                  ("Die Kinder ___ leise. (lesen)", "lesen", "Bei vielen bleibt die Grundform.", "Die Kinder lesen leise."),
                  ("Sie ___ einen Vogel. (sehen)", "sieht", "Aus e wird ie.", "Sie sieht einen Vogel."),
                  ("Du ___ den Mond. (sehen)", "siehst", "Aus e wird ie.", "Du siehst den Mond."),
                  ("Ihr ___ den Film. (sehen)", "seht", "Bei ihr bleibt das e.", "Ihr seht den Film."),
                  ("Es ___ heute Suppe. (geben)", "gibt", "Aus e wird i.", "Es gibt heute Suppe."),
                  ("Du ___ mir die Hand. (geben)", "gibst", "Aus e wird i.", "Du gibst mir die Hand."),
                  ("Ihr ___ uns den Ball. (geben)", "gebt", "Bei ihr bleibt das e.", "Ihr gebt uns den Ball."),
                  ("Er ___ gegen den Ball. (treten)", "tritt", "Aus e wird i, mit tt.", "Er tritt gegen den Ball."),
                  ("Du ___ in die Pfütze. (treten)", "trittst", "Aus e wird i, mit tt.", "Du trittst in die Pfütze."),
                  ("Du ___ mir ein Buch. (empfehlen)", "empfiehlst", "Aus eh wird ieh.", "Du empfiehlst mir ein Buch."),
                  ("Sie ___ das Eis mit Sahne. (empfehlen)", "empfiehlt", "Aus eh wird ieh.", "Sie empfiehlt das Eis."),
                  ("Ich ___ dir den Film. (empfehlen)", "empfehle", "Bei ich bleibt das e.", "Ich empfehle dir den Film."),
              ]]

verb_grundform = [t("Schreibe die Grundform des Verbs.", r, a, "wir ...", f"{r}, wir {a}")
                  for r, a in [("er liest", "lesen"), ("sie sieht", "sehen"), ("es gibt", "geben"), ("er tritt", "treten"),
                               ("du empfiehlst", "empfehlen"), ("du trittst", "treten"), ("ihr seht", "sehen"),
                               ("ihr gebt", "geben"), ("er nimmt", "nehmen"), ("sie fährt", "fahren")]]

verb_baustein = [t("Das Verb hat zwei Teile. Schreibe es in der Grundform zusammen.", r, a, h, f"{r} Grundform: {a}")
                 for r, a, h in [
                     ("Der Junge dreht den Wasserhahn auf.", "aufdrehen", "auf + drehen"),
                     ("Die Mutter stellt das Auto ab.", "abstellen", "ab + stellen"),
                     ("Die Kinder laufen schnell weg.", "weglaufen", "weg + laufen"),
                     ("Der Junge hört nicht zu.", "zuhören", "zu + hören"),
                     ("Die Eltern lesen die Geschichte vor.", "vorlesen", "vor + lesen"),
                     ("Das Mädchen malt das Bild ab.", "abmalen", "ab + malen"),
                     ("Das Kind hebt den Ball auf.", "aufheben", "auf + heben"),
                     ("Der Vater zieht die Jacke an.", "anziehen", "an + ziehen"),
                     ("Opa saugt die Krümel ab.", "absaugen", "ab + saugen"),
                     ("Die Kinder lachen den Clown aus.", "auslachen", "aus + lachen"),
                     ("Tom bringt den Müll weg.", "wegbringen", "weg + bringen"),
                     ("Familie Kurz zieht in das Haus ein.", "einziehen", "ein + ziehen"),
                     ("Mia rechnet die Aufgabe vor.", "vorrechnen", "vor + rechnen"),
                     ("Das Blatt fällt vom Baum ab.", "abfallen", "ab + fallen"),
                 ]]

verb_teilen = [t("Das Verb teilt sich im Satz. Schreibe die zwei fehlenden Wörter hintereinander.", r, a, h, e)
               for r, a, h, e in [
                   ("Papa ___ eine Geschichte ___. (vorlesen)", "liest vor", "Erst das Verb, dann der Baustein.", "Papa liest eine Geschichte vor."),
                   ("Lena ___ den Wasserhahn ___. (aufdrehen)", "dreht auf", "Erst das Verb, dann der Baustein.", "Lena dreht den Wasserhahn auf."),
                   ("Der Hase ___ schnell ___. (weglaufen)", "läuft weg", "Aus au wird äu.", "Der Hase läuft schnell weg."),
                   ("Ich ___ meine Jacke ___. (anziehen)", "ziehe an", "Erst das Verb, dann der Baustein.", "Ich ziehe meine Jacke an."),
                   ("Du ___ mir gut ___. (zuhören)", "hörst zu", "Erst das Verb, dann der Baustein.", "Du hörst mir gut zu."),
                   ("Wir ___ den Müll ___. (wegbringen)", "bringen weg", "Erst das Verb, dann der Baustein.", "Wir bringen den Müll weg."),
                   ("Ole ___ das Bild ___. (abmalen)", "malt ab", "Erst das Verb, dann der Baustein.", "Ole malt das Bild ab."),
                   ("Mama ___ das Rad ___. (abstellen)", "stellt ab", "Erst das Verb, dann der Baustein.", "Mama stellt das Rad ab."),
               ]]

# ------------------------------------------------------------------ Fremdwörter

FREMD = "Fremdwörter"
fremd_bedeutung = [t("Welches Fremdwort passt zu der Erklärung? Schreibe es auf.", r, a, h, f"{r}: {a}")
                   for r, a, h in [("einkaufen gehen", "shoppen", "Es beginnt mit sh. Ein Verb, klein."),
                                   ("Kinder", "Kids", "Es beginnt mit K."), ("Gaststätte", "Restaurant", "Es beginnt mit R."),
                                   ("Arbeit", "Job", "Es beginnt mit J."), ("Geschichte", "Story", "Es beginnt mit St."),
                                   ("Rollbrett", "Skateboard", "Es beginnt mit Sk."),
                                   ("Polizeichef im Wilden Westen", "Sheriff", "Es beginnt mit Sh."),
                                   ("Kleinkind", "Baby", "Es beginnt mit B."), ("Feier", "Party", "Es beginnt mit P."),
                                   ("gemütlich laufen als Sport", "joggen", "Es beginnt mit j. Ein Verb, klein.")]]

fremd_luecke = [t("Hier fehlen Buchstaben. Schreibe das Fremdwort richtig.", l, w, "Fremdwörter schreibt man anders, als man sie spricht.", w)
                for l, w in [("sho__en", "shoppen"), ("Ki_s", "Kids"), ("Rest__rant", "Restaurant"), ("J_b", "Job"),
                             ("Stor_", "Story"), ("Sk_teb__rd", "Skateboard"), ("Sheri__", "Sheriff"), ("Bab_", "Baby"),
                             ("Part_", "Party"), ("jo__en", "joggen")]]

# ------------------------------------------------------------------ Geschichte überarbeiten

GESCH = "Eine Geschichte überarbeiten"
gesch_ersetzen = [t("Das Nomen kommt zweimal vor. Welches Wort passt besser an den zweiten Satzanfang: Er, Sie oder Es?", r, a,
                    "der wird Er, die wird Sie, das wird Es.", e)
                  for r, a, e in [
                      ("Wir finden eine Kiste. Die Kiste klemmt.", "Sie", "Wir finden eine Kiste. Sie klemmt."),
                      ("Alex holt einen Stein. Der Stein ist schwer.", "Er", "Alex holt einen Stein. Er ist schwer."),
                      ("Am Baum hängt ein Schloss. Das Schloss ist rostig.", "Es", "Am Baum hängt ein Schloss. Es ist rostig."),
                      ("Mina sucht ihre Tasche. Die Tasche liegt im Flur.", "Sie", "Mina sucht ihre Tasche. Sie liegt im Flur."),
                      ("Im Gras liegt ein Schlüssel. Der Schlüssel glänzt.", "Er", "Im Gras liegt ein Schlüssel. Er glänzt."),
                      ("Opa baut ein Floß. Das Floß schwimmt gut.", "Es", "Opa baut ein Floß. Es schwimmt gut."),
                      ("Vor uns steht eine Tür. Die Tür quietscht.", "Sie", "Vor uns steht eine Tür. Sie quietscht."),
                      ("Der Deckel wackelt. Der Deckel springt auf.", "Er", "Der Deckel wackelt. Er springt auf."),
                  ]]

gesch_anfang = [z("Die Sätze sind durcheinander. Welcher Satz gehört an den Anfang? Tippe die Nummer.", r, a,
                  "Am Anfang erfährst du, wann und wo die Geschichte spielt.", e)
                for r, a, e in [
                    ("1 Aufgeregt öffnen wir die Kiste.\n2 Es ist ein kalter Morgen.\n3 Auf einmal springt der Deckel auf.", 2, "Satz 2 sagt, wann die Geschichte beginnt."),
                    ("1 Plötzlich bellt ein Hund.\n2 Wir rennen schnell nach Hause.\n3 An einem Sonntag gehen wir in den Wald.", 3, "Satz 3 sagt, wann und wo es losgeht."),
                    ("1 In den Ferien fahren wir an den See.\n2 Dann kippt das Boot um.\n3 Am Ende lachen alle.", 1, "Satz 1 sagt, wann und wo es losgeht."),
                    ("1 Zum Schluss essen wir Kuchen.\n2 Danach packt Lea die Geschenke aus.\n3 Heute hat Lea Geburtstag.", 3, "Satz 3 ist der Anfang."),
                ]]

gesch_schluss = [z("Welcher Satz passt an den Schluss der Geschichte? Tippe die Nummer.", r, a,
                   "Am Schluss ist das Problem gelöst.", e)
                 for r, a, e in [
                     ("1 Wir suchen einen Stein.\n2 Endlich ist die Kiste offen.\n3 Aber sie klemmt.", 2, "Satz 2: Das Problem ist gelöst."),
                     ("1 Zuerst suchen wir im Keller.\n2 Die Katze ist weg.\n3 Am Abend liegt sie wieder in ihrem Korb.", 3, "Satz 3: Alles ist wieder gut."),
                     ("1 Glücklich fahren wir nach Hause.\n2 Das Rad hat einen Platten.\n3 Papa holt das Flickzeug.", 1, "Satz 1 ist der Schluss."),
                     ("1 Es regnet in Strömen.\n2 Wir haben keinen Schirm dabei.\n3 Zum Glück nimmt uns Oma im Auto mit.", 3, "Satz 3: Das Problem ist gelöst."),
                 ]]

gesch_ganz = [z("Eine Zeile ist kein ganzer Satz. Tippe die Nummer.", r, a, "Ein ganzer Satz hat ein Verb.", e)
              for r, a, e in [
                  ("1 Wir suchen einen Stein.\n2 Ein Werkzeug.\n3 Alex schlägt gegen das Schloss.", 2, "In Zeile 2 fehlt das Verb."),
                  ("1 Der schwere Deckel.\n2 Die Kiste klemmt.\n3 Wir sind aufgeregt.", 1, "In Zeile 1 fehlt das Verb."),
                  ("1 Mina läuft ins Haus.\n2 Sie knallt die Tür zu.\n3 Voller Zorn.", 3, "In Zeile 3 fehlt das Verb."),
                  ("1 Papa ruft Hallo.\n2 Schlechte Laune.\n3 Mina jammert laut.", 2, "In Zeile 2 fehlt das Verb."),
              ]]

# ------------------------------------------------------------------ Pakete

def alles():
    return [
        uebung("s oder ß: alle Wörter", LW2, "ß", lw2_luecke, "Das sind alle 20 Lernwörter von Blatt Nr. 2."),
        uebung("Im Satz: alle Wörter", LW2, "ß", lw2_satz, "Jedes Lernwort von Blatt Nr. 2 kommt einmal vor."),
        uebung("Mehrzahl", LW2, "ß", lw2_mehrzahl),
        uebung("Grundform", LW2, "ß", lw2_grundform),
        uebung("Wo fehlt das h: alle Wörter", LW3, "h", lw3_luecke, "Das sind alle 21 Lernwörter von Blatt Nr. 3."),
        uebung("Im Satz: alle Wörter", LW3, "h", lw3_satz, "Jedes Lernwort von Blatt Nr. 3 kommt einmal vor."),
        uebung("Mehrzahl", LW3, "h", lw3_mehrzahl),
        uebung("Verben mit h", LW3, "h", lw3_form),
        uebung("Wortfamilien", DH, "h", dh_familie, "Der Wortstamm hilft beim Merken."),
        uebung("Wortstamm finden", DH, "h", dh_stamm),
        uebung("Im Satz finden", DH, "h", dh_satz),
        uebung("Silben trennen", DH, "h", dh_silben),
        uebung("Adjektive bilden", ADJ, "ig", adj_bilden),
        uebung("ig oder lich", ADJ, "ig", adj_endung),
        uebung("Nomen im Adjektiv", ADJ, "ig", adj_nomen),
        uebung("Gefühle und Gedanken", NOM, "N", nom_abstrakt, "Auch Gefühle und Gedanken sind Nomen. Man schreibt sie groß."),
        uebung("Großschreiben", NOM, "N", nom_gross),
        uebung("Nomen mit heit und keit", NOM, "N", nom_heitkeit),
        uebung("Nomen mit ung bilden", NOM, "N", nom_ung),
        uebung("Verb im Nomen", NOM, "N", nom_ung_verb),
        uebung("Wortbaustein am Ende", NOM, "N", nom_baustein),
        uebung("Personalformen", VERB, "V", verb_person, "ich e, du st, er sie es t, wir en, ihr t, sie en"),
        uebung("Wortstamm", VERB, "V", verb_stamm),
        uebung("Unregelmäßige Verben", VERB, "V", verb_unreg),
        uebung("Grundform finden", VERB, "V", verb_grundform),
        uebung("Verben mit Wortbaustein", VERB, "V", verb_baustein, "Manche Wortbausteine stehen im Satz getrennt vom Verb."),
        uebung("Getrennte Verben einsetzen", VERB, "V", verb_teilen),
        uebung("Bedeutung", FREMD, "F", fremd_bedeutung),
        uebung("Richtig schreiben", FREMD, "F", fremd_luecke),
        uebung("Er, Sie oder Es", GESCH, "G", gesch_ersetzen, "Wiederholungen machen eine Geschichte langweilig."),
        uebung("Anfang finden", GESCH, "G", gesch_anfang),
        uebung("Schluss finden", GESCH, "G", gesch_schluss),
        uebung("Ganze Sätze", GESCH, "G", gesch_ganz),
    ]


def auswahl(liste, stellen):
    return [liste[i] for i in stellen]


def probe():
    g = "Probe für die Klassenarbeit"
    return [
        uebung("1 Lernwörter Nr. 2", g, "1", auswahl(lw2_luecke, [1, 3, 5]) + auswahl(lw2_satz, [7, 9, 15, 18])),
        uebung("2 Lernwörter Nr. 3", g, "2", auswahl(lw3_luecke, [1, 6, 8, 12]) + auswahl(lw3_satz, [9, 16, 20])),
        uebung("3 Wörter mit Dehnungs-h", g, "3", auswahl(dh_familie, [0, 3]) + auswahl(dh_satz, [1, 3]) + auswahl(dh_silben, [2, 9])),
        uebung("4 Adjektive mit ig und lich", g, "4", auswahl(adj_bilden, [0, 2, 17, 21]) + auswahl(adj_endung, [3, 7])),
        uebung("5 Nomen für Gefühle", g, "5", auswahl(nom_abstrakt, [0, 5, 9]) + auswahl(nom_gross, [0, 8])),
        uebung("6 Nomen mit heit, keit, ung", g, "6", auswahl(nom_heitkeit, [0, 2, 5, 11]) + auswahl(nom_ung, [0, 3])),
        uebung("7 Personalformen", g, "7", auswahl(verb_person, [1, 2, 4, 9]) + auswahl(verb_unreg, [0, 3, 9, 11])),
        uebung("8 Verben mit Wortbaustein", g, "8", auswahl(verb_baustein, [1, 4, 6, 11]) + auswahl(verb_teilen, [0, 2])),
        uebung("9 Fremdwörter", g, "9", auswahl(fremd_bedeutung, [2, 5, 9]) + auswahl(fremd_luecke, [6])),
        uebung("10 Geschichte überarbeiten", g, "10", auswahl(gesch_ersetzen, [0, 1]) + auswahl(gesch_anfang, [0]) + auswahl(gesch_ganz, [0])),
    ]


# ---------------------------------------------------------------- Diktat (ab dem Build mit Aufgabenart "diktat")

def dik(wort, satz, hinweis):
    """Die App liest Wort und Satz vor, das Kind tippt das Wort. Der Satz wird nie gezeigt."""
    return {"art": "diktat", "frage": "Hör zu und schreibe das Wort.", "rechnung": satz, "antwort": wort,
            "hinweis": hinweis}


TIPP_SZ = "Hör genau hin: s oder ß? Nomen schreibst du groß."
TIPP_H = "Achte auf das h. Nomen schreibst du groß."

DIKTAT2_NOMEN = [dik(w, s, TIPP_SZ) for w, s in [
    ("der Gruß", "Ich schicke dir einen lieben Gruß."), ("der Strauß", "Der Strauß ist ein großer Vogel."),
    ("der Spaß", "Das Spiel macht uns viel Spaß."), ("das Gras", "Im Sommer ist das Gras grün."),
    ("der Fuß", "Mein linker Fuß tut weh."), ("der Spieß", "Auf dem Grill liegt ein Spieß."),
    ("der Kloß", "Zum Braten gibt es einen Kloß."), ("das Floß", "Wir fahren mit dem Floß über den See."),
    ("die Maus", "Die kleine Maus frisst Käse."), ("die Gans", "Die Gans schnattert laut."),
]]
DIKTAT2_VERBEN = [dik(w, s, "Hör genau hin: s oder ß? Verben schreibst du klein.") for w, s in [
    ("beißt", "Der Hund beißt in den Knochen."), ("heißt", "Meine Freundin heißt Lena."),
    ("gießt", "Opa gießt die Blumen."), ("fließt", "Der Bach fließt durch das Tal."),
    ("liest", "Mama liest ein Buch."), ("genießt", "Sie genießt die warme Sonne."),
    ("schmeißt", "Er schmeißt den Ball weit weg."), ("schließt", "Papa schließt die Tür."),
    ("rast", "Das Auto rast über die Straße."), ("löst", "Tim löst das Rätsel."),
]]
DIKTAT3_NOMEN = [dik(w, s, h) for w, s, h in [
    ("der Zahn", "Mir wackelt ein Zahn.", TIPP_H), ("die Höhle", "Der Bär schläft in seiner Höhle.", TIPP_H),
    ("die Zahl", "Die Zahl sieben mag ich am liebsten.", TIPP_H), ("das Ohr", "Ich flüstere dir etwas ins Ohr.", TIPP_H),
    ("das Jahr", "Ein Jahr hat zwölf Monate.", TIPP_H), ("die Uhr", "Die Uhr zeigt halb acht.", TIPP_H),
    ("der Föhn", "Nach dem Baden brauche ich den Föhn.", TIPP_H),
    ("der Kloß", "Der Kloß schmeckt mit Soße am besten.", "Hier kommt kein h. Denk an das ß am Ende."),
    ("der Bohrer", "Der Bohrer macht ein Loch in die Wand.", TIPP_H), ("die Sahne", "Auf dem Kuchen ist Sahne.", TIPP_H),
    ("das Mehl", "Für den Teig brauchen wir Mehl.", TIPP_H), ("die Bohne", "Im Garten wächst eine Bohne.", TIPP_H),
]]
DIKTAT3_REST = [dik(w, s, "Achte auf das h. Dieses Wort schreibst du klein.") for w, s in [
    ("fahren", "Wir fahren morgen zu Oma."), ("fühlen", "Die Katze kann ich weich fühlen."),
    ("rühren", "Du musst den Teig gut rühren."), ("wohnen", "Wir wohnen in einem Haus mit Garten."),
    ("zehn", "Ich habe zehn Finger."), ("kühl", "Am Abend wird es kühl."),
    ("wühlen", "Die Schweine wühlen im Schlamm."), ("ohne", "Ich gehe nicht ohne Jacke raus."),
    ("nehmen", "Wir nehmen den Bus zur Schule."),
]]


def diktat():
    return [
        uebung("Diktat: Nomen", LW2, "ß", DIKTAT2_NOMEN, "Du hörst das Wort, einen Satz und noch einmal das Wort. Schreibe das Nomen mit Begleiter."),
        uebung("Diktat: Verben", LW2, "ß", DIKTAT2_VERBEN, "Du hörst das Wort, einen Satz und noch einmal das Wort."),
        uebung("Diktat: Nomen", LW3, "h", DIKTAT3_NOMEN, "Du hörst das Wort, einen Satz und noch einmal das Wort. Schreibe das Nomen mit Begleiter."),
        uebung("Diktat: andere Wörter", LW3, "h", DIKTAT3_REST, "Du hörst das Wort, einen Satz und noch einmal das Wort."),
    ]


def pruefe(paket):
    """Kleine Sicherungen: keine leeren Felder, keine Gedankenstriche, keine doppelte Aufgabe in einer Übung."""
    n = 0
    for u in paket["uebungen"]:
        gesehen = set()
        for a in u["aufgaben"]:
            n += 1
            assert a["frage"] and a["rechnung"] and a["antwort"], a
            assert a["antwort"] == a["antwort"].strip(), a
            for feld in a.values():
                assert "–" not in feld and "—" not in feld, a
            if a["art"] == "diktat":
                # Das Wort muss im Satz vorkommen, sonst passt das Gesprochene nicht zusammen
                assert a["antwort"].split()[-1] in a["rechnung"], a
            schluessel = (a["frage"], a["rechnung"])
            assert schluessel not in gesehen, a
            gesehen.add(schluessel)
    return n


def schreibe(name, titel, uebungen):
    paket = {"klasse": "Klasse 3", "fach": "Deutsch", "arbeit": titel, "uebungen": uebungen}
    n = pruefe(paket)
    pfad = os.path.join(ZIEL, name)
    with open(pfad, "w", encoding="utf-8") as f:
        json.dump(paket, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{name}: {len(uebungen)} Übungen, {n} Aufgaben")


if __name__ == "__main__":
    schreibe("deutsch-klassenarbeit-2026-12-11-alles.json", "Deutscharbeit 11.12. Alles üben", alles())
    schreibe("deutsch-klassenarbeit-2026-12-11-probe.json", "Deutscharbeit 11.12. Probe", probe())
    schreibe("deutsch-klassenarbeit-2026-12-11-diktat.json", "Deutscharbeit 11.12. Diktat", diktat())
