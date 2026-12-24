# Foutenregister

Punten waar het spel afweek van het echte dorp. Coördinaten zijn spelcoördinaten (x, z in meters): RD-x = x + 138200, RD-y = 399800 − z. Werk deze lijst bij na elke ronde: controleren, oplossen, opnieuw testen.

## Opgelost
| Plek | Wat was er mis | Echte situatie en bron | Oplossing | Snelheid |
|---|---|---|---|---|
| Hele spel | Je botste tegen auto's zonder ze te raken: de botsvorm was een te grote cirkel | Maten van de automodellen zelf | Afgeronde rechthoek per auto, zelfde model en stand als het beeld | Gelijk |
| Hele spel | Spelersauto was 2,38 m breed | Gewone auto: ongeveer 2,05 m met spiegels | Model smaller gemaakt | Gelijk |
| Hele spel | Lopen was op de telefoon bijna niet te vinden | n.v.t. | Vaste knop Uitstappen/Instappen, ronde joystick, knop Ren | Gelijk |
| Oostrand (x > 1800) | Wegen en stoepen ontbraken: huizen stonden in het gras | BGT liep in ons bestand maar tot RD-x 140000 | Laatste strook opgehaald en alles opnieuw gebouwd | Iets meer kaart |
| Tuinen, hele dorp | Bijna alle tuinen waren tegels (7% gras) | Infraroodfoto's lente en zomer (Beeldmateriaal/PDOK): 40% gras, 12% border, 47% steen | Groenkaart van 0,5 m, kleur en soort bestrating per tuin gemeten | 1 kaart per tegel extra |
| Akkers en opslagterreinen, 90 plekken | Gras waar de grond kaal is | Luchtfoto 2026 | Kale grond getekend | Gelijk |
| Proosdijstraat en andere wegen, 210 stukken strook | Fietsstrook lag als los pad achter een stoeprand | Luchtfoto 2026: strook op de rijbaan | Stoeprand weg. Kleur van strook en weg per stuk vergeleken: 55 stukken krijgen dezelfde klinkers, de rest is rood of grijs zoals op de foto | Gelijk |
| Eikenboschweg (−300, 560) | Stroken grijs en met stoeprand, omdat bomen de streepjes afdekken | Luchtfoto 2026: rode stroken, beide kanten | Alleen beoordeeld waar de weg zichtbaar is, onder bomen doorgetrokken | Gelijk |
| Alle wegen | Wegverf bestond uit vage vlekken | Luchtfoto 2026 (12,5 cm) | Ruim 19.000 scherpe strepen en lijnstukken, breedte gemeten | 1 tekenopdracht per tegel |
| 217 drempels en plateaus | Tanden ontbraken of waren een klodder | Luchtfoto 2026, allemaal met het oog nagelopen | Tanden in het gemeten ritme | Idem |
| 9 zebrapaden | Scheve, samengesmolten banen | Luchtfoto 2026, allemaal met het oog nagelopen | Rechte banen van 0,5 m | Idem |
| Wegen onder bomen en bij auto's | Autodaken en takken werden witte verf | Luchtfoto en hoogtekaart AHN | Verf moet met de weg meelopen of een vast ritme hebben | Minder werk |
| Alle bomen | Bladeren onderin waren zwart | n.v.t. | Licht van onderaf op het blad | Gelijk |
| Rood asfalt | Rimpelpatroon in de korrel | n.v.t. | Andere korrelberekening | Gelijk |
| Hele dorp | Je botste tegen niets: 5 km aan onzichtbare muurlijnen (luifels, carports, overstekken), dingen die nog niet geladen waren, een te grote cirkel om voetgangers en een tunnelmuur onder een viaduct | Zichtbare muur op ooghoogte, per 50 cm nagemeten | Botslijn alleen waar een zichtbare muur staat, hoogte telt mee, ongeladen dingen tellen niet mee. Controle: `spookmuur.py`, `rijtest.py`, `rijvrij.py` | Minder werk |
| Alle rijstroken | 1.300 bomen, hekken, lantaarns, hagen en auto's stonden te dicht op de rijlijn | Echte wegbreedte uit de BGT | Rijstrook per weg gemeten; losse dingen naast het wegdek gezet | Gelijk |
| Bomen langs de weg | Kronen hingen tot 1 à 2 m boven de weg en waren 40 tot 60% te breed | Wettelijke vrije hoogte: 4,5 m boven de rijbaan. Kroonbreedte uit AHN | Kroon begint boven de weg op 4,6 m, boven een fietspad op 3,2 m; breedte volgt de meting | Gelijk |
| 6.000 struiken | Stonden midden op de stoep | BGT | Weggehaald | Sneller |
| 10.662 dakkapelramen | Staken naast of boven hun muur uit, ook in de zijwangen | 3DBAG | Raam past nu binnen het muurvlak; schuine zijwangen hebben geen raam. Controle: `zwevend.py` | Sneller |
| 377 plekken op de weg | Witte ronde vlek: een lantaarnkap van boven gezien | Luchtfoto 2026 | Weggehaald (`p2d_vlek.py`) | Gelijk |
| 7 weglijnen | Route liep door gras of een vijver | BGT en luchtfoto 2026 | Niet meer gebruikt voor route en verkeer | Gelijk |
| Telefoon | Beeld was wazig (soms maar 0,7 pixel per schermpunt) | n.v.t. | Begint op 1,8 tot 2,2 en zakt nooit onder 1,35. Eerst gaan verre details omlaag | Past zich aan |
| Doorgetrokken en dubbele strepen | 775 lange lijnen waren nog een vage baan; dubbele strepen waren één dikke | Luchtfoto 2026 | 4.580 scherpe lijnstukken langs de gemeten lijn, dubbel waar de foto dubbel toont (`p2e_lang.py`) | Gelijk |
| 58 rijen haaientanden en blokjes | Ronde vlekken | Luchtfoto 2026, alle rijen met het oog nagelopen | 144 driehoeken en 247 blokjes op hun echte plek en maat (`p2f_tand.py`) | Gelijk |
| Randen van strepen | Rafelig: de oude vlek stak onder de scherpe streep uit | n.v.t. | 1.200 m² oude vlek weggehaald | Gelijk |
| 300 losse strepen en 7 lijnen op de weg | Geen verf maar een lantaarnarm, paal, stoeprand, autodak of stam, van boven gezien | Luchtfoto 2026, alle 607 losse strepen met het oog nagelopen | Weggehaald (`p2g_schoon.py`, lijst in `wegverf.json`) | Gelijk |
| Onderbroken dubbele middenlijn, 145 plekken | Eén dikke vlek per streepje | Luchtfoto 2026, dwars op de lijn nagemeten | Twee dunne streepjes naast elkaar (`p2h_dubbel.py`) | Gelijk |
| Klus of race stoppen | Race begon vanzelf opnieuw, twee startpunten lagen op dezelfde plek | n.v.t. | Startpunten uit elkaar; pas weer starten als je 9 m weg bent | Gelijk |
| Scooterrace | Tegenstanders reden op een fiets | n.v.t. | Scooters met bestuurder | Gelijk |
| Racestuur | Turboknop werd gevraagd maar niet bewaard | n.v.t. | Bewaard. Wie het stuur al had ingesteld, moet dat één keer opnieuw doen | Gelijk |
| Hele dorp | Kleur van gevels was geheel geschat | Luchtfoto 2026 staat schuin: strook muur aan de zonkant zichtbaar | 1.387 panden gemeten, 804 overgenomen van gelijke huizen; de rest blijft geschat | Gelijk |
| Hele dorp | Luifels, carports, schuurtjes en trafohuisjes buiten de BAG ontbraken | BGT en hoogtedata | 1.244 luifels en carports en 311 bijgebouwen geplaatst; 957 luifels niet, hoogte onbetrouwbaar | Iets meer werk |
| Heuneind, Eikenbosch en andere nieuwbouw | Platte dozen in plaats van puntdaken | Luchtfoto 2026 | 47 puntdaken; bij 21 is de goothoogte geschat | Gelijk |
| 30 bouwplaatsen, ook (−339, 347) en (−321, 247) | Betonplaat waar niets staat | Luchtfoto april 2026 | Weggehaald | Gelijk |
| (−806, 895), (−29, 505), (360, 421) | Stonden hier als ontbrekende schuurtjes | 3DBAG | Onterechte melding: ze staan er | Gelijk |
| Kruisingen en rotondes | Verkeer deed overal alsof rechts voorrang heeft | Haaientanden van de luchtfoto en B6-borden | Verkeer volgt de echte voorrang en stopt bij zebra's | Gelijk |
| Alle asfaltwegen | Rechthoekige donkere vlakken die er niet zijn | Eigen controle | Weggehaald | Gelijk |

## Open
| Plek | Wat klopt er (nog) niet | Wat is ervoor nodig |
|---|---|---|
| Alle gevels | Plaats, hoogte en dakvorm zijn gemeten, de kleur bij een deel. Ramen, deuren en winkelpuien zijn geschat naar bouwjaar en straat | Foto's vanaf de straat. De luchtfoto toont muren niet of overbelicht |
| Pijlen, teksten, overwegkruis en haaientanden onder bomen | Staan er wel, maar minder scherp dan de strepen | Eigen vormherkenning; onder takken een foto vanaf de straat |
| 37 fietspaden langs een rijbaan | Niet te zien of het een strook of een los pad is: er hangen bomen voor | Straatfoto of kijken ter plekke |
| Bomen | Plek, hoogte en kroonbreedte zijn gemeten. Loof of naald is afgeleid uit kleur en vorm op de foto's; de precieze soort is een gok | Boomsoortenlijst van de gemeente |
| Geparkeerde auto's, mensen, verkeer | Verzonnen, op echte parkeervakken en stoepen | Kan niet anders |
| Kruising N65 | Portaal met verkeerslichten boven de weg ontbreekt, er staan losse palen | Namaken naar straatfoto |
| Beukendreef, Schoolmeesterlaan | Vernieuwde weg en pumptrackbaan (2026) ontbreken | Foto van de nieuwe situatie |
| Monumenten | Spitsboogramen, luiken en de gele banden in de kerk ontbreken | Namaken naar foto |
| Fietstunnel onder het spoor | Kleur van de betonnen wanden is geschat; naast het dek loopt het pad nog wat op | Foto ter plekke |

## 23-12-2026: spel valt uit op de telefoon
- Melding: het spel valt steeds uit en laadt opnieuw. Vermoedelijke oorzaak: te veel geheugen (niet gemeten op een echt toestel).
- Gedaan: telefoons gebruiken minder geheugen, en na uitvallen start het spel vanzelf in een lichte stand.
- Nog te controleren op een echte telefoon.

## 23-12-2026: rondgang door het dorp
- Hersteld: lantaarns, bomen en auto's in gebouwen of door elkaar; roodbruine ruiten; groengele klinkers; witte vlekken op de weg die takken waren; te veel mensen met felle jassen.
- Hersteld: het spel zoekt nu zelf naar een nieuwe versie, ook tijdens het laden. De stap naar deze uitgave kan nog één of twee keer sluiten en opnieuw openen vragen.
- Nieuw: laadpalen, boomsoorten en maximumsnelheden uit open data van de gemeente; kleuren in Koningsoord volgens het beeldkwaliteitplan (richtlijn, geen bewijs per huis).
- Open: de meeste ramen, deuren en veel gevelkleuren zijn geschat. Niet getest op een echte telefoon.

## 24-12-2026: echter op bewijs
- Hersteld: je reed door bijna alle hekken, tuinmuurtjes en geluidsschermen heen. Ze stonden voor het botsen allemaal op één plek.
- Hersteld: op de Burgemeester Bechtweg dook je auto bij het viaduct ruim 6 m omlaag; kuil van 2 m in de weg langs het spoor; bobbels onder viaducten; een muur dwars over het spoor bij de fietstunnel; zwevende bomen; de naad in Koningsoord en de knik in de snelwegstreep. Bron: AHN, BGT, luchtfoto 2026.
- Nieuw naar foto: kunstwerken, borden, vangrails, lichtmasten en eiken langs de N65 en A65, enkele huizen, lantaarns, houten bruggen. Bronnen: Panoramax (Peter Bremer, CC BY-SA 4.0), standbeelden.vanderkrogt.net, tilburgwijzer.nl, bestemmingsplannen gemeente Tilburg.
- Nieuw: mensen met echte lichaamsvormen (MakeHuman, CC0); 103 ontbrekende stukken huis (BAG).
- Open: van 1.387 van de 11.698 panden is de gevelkleur gemeten, de rest is geschat of afgeleid. Niet getest op een echte telefoon.

## 24-12-2026: oude versie blijft staan
- Melding: na een uitgave bleef de oude versie op de telefoon staan. In een nagebootste iPhone kwam de update wel binnen; de oorzaak op het echte toestel is niet gevonden.
- Nieuw: Instellingen, Versie: datum van je versie en de knop Spel verversen. `verversen.html` staat buiten het slot en werkt ook vanuit een oude versie. Voortgang en sleutel blijven staan.
- Hersteld: één mislukt bestand brak de hele update af. Nu krijgt elk bestand drie kansen (`sw.js`).

## 24-12-2026: racestuur
- Melding: rijden met een stuurset lukt niet. Merk en apparaat onbekend, dus de oorzaak is niet bevestigd.
- Nieuw: instellen in 5 stappen, daarna pas flippers, koppeling en pook. Knop in het menu zodra het spel een stuur ziet. Tijdens het instellen zie je wat er beweegt.
- Hersteld: sturen met Xbox in de naam en pedalen die als knop binnenkomen worden herkend. Achteruit kan nu ook zonder flippers.
- Getest met vier soorten nagebootste sturen, nooit met een echt stuur.

## 24-12-2026: tegenkracht in het stuur
- Melding: het stuur (Thrustmaster) geeft geen tegenkracht. Het spel las het stuur alleen uit.
- Nieuw: Instellingen, Racestuur en pedalen, Tegenkracht aanzetten, met een schuif voor de sterkte. Voor T300RS, T248, TX, TS-XW en TS-PC, in Chrome of Edge op de computer. Andere typen krijgen niets gestuurd en tonen een code.
- Veilig: hooguit 60% van de motor, eerst een meting welke kant hij op duwt, 0 bij pauze, en stopt vanzelf als het spel vastloopt.
- Getest met een nagebootst stuur, nooit met een echt stuur. Onzeker is of het stuur zijn motor vrijgeeft aan de browser.

## 24-12-2026: stuur zonder instellen
- Wens: het stuur moet vanzelf werken, zoals in een normale racegame.
- Nieuw: het spel herkent het stuur zelf. Het eerste pedaal dat je intrapt is het gas, het volgende de rem (om te wisselen bij Instellingen). Een eigen instelling blijft staan.
- Tegenkracht: bij de eerste rit vraagt de browser één keer toestemming, daarna start hij vanzelf. Alleen voor T300RS, T248, TX, TS-XW en TS-PC.
- Getest met zeven soorten nagebootste sturen, nooit met een echt stuur.

## 24-12-2026: Stuurhulp voor Windows
- Melding: sturen werkt, maar geen tegenkracht (T248R op Windows). Waarschijnlijk laat Windows de browser niet bij de motor; niet bevestigd op het toestel zelf.
- Nieuw: Stuurhulp, een klein Windows-programma dat de kracht uit het spel via de driver aan het stuur geeft. Het spel biedt het aan bij de eerste rit en verbindt daarna vanzelf.
- Veilig: luistert alleen op de eigen pc en alleen naar dit spel, hooguit 60% van de motor, kracht 0 als het spel stilvalt.
- Getest in een nagebootste Windows met een nagemaakt stuur. Nooit getest op echt Windows of met een echt stuur. Het programma is niet ondertekend, dus Windows kan waarschuwen.

## 24-12-2026: kracht vanzelf aan
- Wens: het spel openen en meteen tegenkracht hebben, zonder eerst Stuurhulp te openen.
- Nieuw: vinkje in Stuurhulp om vanzelf mee te starten met Windows (uit te zetten met hetzelfde vinkje). Hij staat dan onzichtbaar klaar bij de klok. Het spel blijft zelf proberen te verbinden.
- Wie de eerste Stuurhulp al had, moet die sluiten en de nieuwe downloaden bij Instellingen.
- Getest in een nagebootste Windows, nooit op echt Windows of met een echt stuur.

## 24-12-2026: meer een game
- Wens: springen, klimmen, mensen kunnen aanrijden, een stuur dat na een bocht terugdraait en meer te doen.
- Nieuw: springen en klimmen op hekken, auto's en lage daken; voetgangers en fietsers die vallen en weer opstaan (kinderen springen altijd weg); in bijna elke auto instappen; zeven missies; ander rijgedrag en meer kracht naar het midden in het racestuur.
- Hersteld: een fietser die stilstond kon bij 60 beelden per seconde nooit meer wegrijden.
- Getest in een browser zonder videokaart. Nooit getest op een echte telefoon of met een echt stuur.
