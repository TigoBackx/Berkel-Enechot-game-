# Werkafspraken voor Claude

Rijspel in het echte Berkel-Enschot (three.js, installeerbare web-app). De map is openbaar en staat via GitHub Pages online, maar alleen de gebruiker en vrienden mogen spelen. Daarom is alles in `x/` versleuteld.

## Nooit doen
- Het wachtwoord, een ontsleuteld bestand of persoonlijke gegevens in deze map of in een commit zetten.
- Zelf een nieuw wachtwoord maken zonder dat de gebruiker erom vraagt: dan worden alle 130 MB opnieuw geüpload en moet iedereen opnieuw inloggen.

## Aanpassen
1. Vraag de gebruiker om het wachtwoord en zet het in de omgevingsvariabele `SLOT` (niet in een bestand in deze map). Nodig: `pip install cryptography`.
2. `python3 slot.py open <werkmap buiten deze map>` haalt alles eruit. `js/`, `index.html` en `stijl.css` zijn het spel, `a/` en `t/` het dorp, `bouw/` de bouwscripts en tests (`bouw/lees-mij.txt`).
3. Pas aan en test met een lokale server in de werkmap. `bouw/doe.mjs`, `rij.mjs`, `stuurtest.mjs` en `geluidtest.mjs` testen lopen, rijden, racestuur en geluid. `looptest.mjs staand|liggend` test lopen op de telefoon, `reeks.mjs bots_test.json 0` en `rijbots_test.json` de botsingen met auto's, `apptest.mjs` het slot, offline spelen en bijwerken. Het spel zelf: `node speltest.mjs <wat> <pc|staand|liggend> [nr]` met `start`, `klus` 1 tot 4 (taxi, pizza, verzamelen, garage en kaart), `races` (`0a110` = race 0, auto, bestuurder op 110%; `2s` = scooter), `pol` en `stop`. Botsingen meten doe je met de politie uit (`T.gm.politie=0`), anders tellen politieauto's mee.
4. `python3 slot.py dicht <werkmap>` versleutelt. Alleen veranderde bestanden krijgen een nieuwe naam; de vorige versie blijft één ronde staan voor wie nu speelt.
5. Werk `FOUTEN.md` bij: wat was er mis, wat is de echte situatie met bron, wat is de oplossing, en wat staat nog open.
6. Commit in het Nederlands en push naar `main`.

## Het dorp opnieuw bouwen
- `bouw/alles.sh` draait alle stappen op volgorde: `p1_raster p2_photo p7_streep p2b_strook p2c_strepen p2d_vlek p2e_lang p2f_tand p2g_schoon p2h_dubbel p3_ground p4_build p4c_groen p5_obj p5b_tuin p6_pack p7_blad p8a_muur p8_vrij p8b_kroon p9_pak`. Losse stappen: `sh alles.sh "p3_ground p6_pack p7_blad p8a_muur p8_vrij p8b_kroon p9_pak"`. `p7_blad` leest de oorspronkelijke bomen uit `data/blad0`.
- `p2c_strepen` haalt strepen uit de strepenkaart en wist ze daar. Zet dus eerst de kaarten van `p2_photo` terug (`data/out/mk0`) en draai `p7_streep` en `p2b_strook` opnieuw. Ook `p2e_lang` (lange lijnen, dubbele strepen) en `p2f_tand` (haaientanden, blokjes, rafelranden) wissen in die kaart: bewaar `*m.webp` en `strepen.pkl` van vóór de stap en zet ze terug als je hem overdoet.
- Brondata: `fetch_*.py` (BGT, BAG, 3DBAG, AHN, luchtfoto's 2026, infrarood). De kaart loopt tot RD-x 140200, niet 140000.
- Met het oog nagelopen lijsten: `fietssym.json` (fietssymbolen) en `wegverf.json` (geen drempel, wel zebra, geen haaientand, geen streep). `kijk_drempels.py` en `kijk_strepen.py` maken controleplaatjes.
- Controle: `geocheck.py` (kaart tegen luchtfoto), `gebouwcheck.py` (gebouwen tegen BAG en AHN), `plekken.py` (straatbeeld naast de luchtfoto), `audit.py` (obstakels op de weg), `spookmuur.py` (botslijn zonder muur, moet 0 zijn), `rijvrij.py` (iets in een rijstrook), `zwevend.py` (raam zonder muur), `python3 rijtest.py 35 1 [1]` (automatische bestuurder die elke botsing opschrijft, laatste 1 = met voetgangers).

## Afspraken over het dorp
- Niets verzinnen: alles uit open data of gemeten op de luchtfoto. Wat geschat is, staat in `FOUTEN.md` onder Open.
- Gebouwen nooit weglaten om sneller te zijn. Drie beeldstanden: Vlot, Mooi, Ultra.
- Botsen gebeurt met dezelfde vorm als het beeld (`vak` in `wereld.js` en `spel.js`). Verander je een model, controleer dan de botstest. Test álle soorten dingen, niet alleen auto's: muren, hekken, bomen, borden, hagen, mensen.
- Spelonderdelen mogen verzonnen zijn (geld, klussen, races, politie), de plekken en straten niet: klussen starten bij echte adressen.
- Lopen, scooter en auto: knop Uitstappen/Instappen of toets F.

## Opbouw van het spel
- `spel.js` rijden, botsen, camera. `game.js` klussen, races, politie, geld, levels. `kaart.js` grote kaart. `plekken.js` echte adressen. `effect.js` vonken en turbo. `klank.js` geluid. `stuur.js` racestuur. `wereld.js` en `mat.js` het dorp.
- Voortgang staat in `localStorage['be.game']`. Wijzig je de vorm, laat oude gegevens dan werken.
- Startpunten van klussen moeten minstens 26 m uit elkaar liggen. Anders start na het stoppen meteen de andere klus.

## Opbouw van het slot
- `index.html` en `slot.js`: wachtwoordpagina. PBKDF2 (600.000 rondes) opent de sleutel uit `slot.json`; die komt niet-uitleesbaar in IndexedDB.
- `sw.js`: ontsleutelt bestanden onderweg en bewaart ze (versleuteld) voor offline. `V` wordt door `slot.py` ingevuld.
- `verversen.html`: haalt opgeslagen bestanden weg en opent de nieuwste versie; voortgang en sleutel blijven. Onversleuteld, bevat niets van het spel.
- iPhone: de app op het beginscherm heeft een eigen opslag, dus het wachtwoord moet dáár ingevuld worden.

## Communicatie
Nederlands, kort en direct, eerlijk over wat niet te testen is (echte iPhone, echt racestuur, snelheid op een echte videokaart, geluid op gehoor).
