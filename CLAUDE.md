# Werkafspraken voor Claude

Rijspel in het echte Berkel-Enschot (three.js, installeerbare web-app). De map is openbaar en staat via GitHub Pages online, maar alleen de gebruiker en vrienden mogen spelen. Daarom is alles in `x/` versleuteld.

## Nooit doen
- Het wachtwoord, een ontsleuteld bestand of persoonlijke gegevens in deze map of in een commit zetten.
- Zelf een nieuw wachtwoord maken zonder dat de gebruiker erom vraagt: dan worden alle 127 MB opnieuw geüpload en moet iedereen opnieuw inloggen.

## Aanpassen
1. Vraag de gebruiker om het wachtwoord en zet het in de omgevingsvariabele `SLOT` (niet in een bestand in deze map). Nodig: `pip install cryptography`.
2. `python3 slot.py open <werkmap buiten deze map>` haalt alles eruit. `js/`, `index.html` en `stijl.css` zijn het spel, `a/` en `t/` het dorp, `bouw/` de bouwscripts en tests (`bouw/lees-mij.txt`).
3. Pas aan en test met een lokale server in de werkmap. `bouw/doe.mjs`, `rij.mjs`, `stuurtest.mjs` en `geluidtest.mjs` testen lopen, rijden, racestuur en geluid. `apptest.mjs` test het slot, offline spelen en bijwerken.
4. `python3 slot.py dicht <werkmap>` versleutelt. Alleen veranderde bestanden krijgen een nieuwe naam; de vorige versie blijft één ronde staan voor wie nu speelt.
5. Commit in het Nederlands en push naar `main`.

## Opbouw van het slot
- `index.html` en `slot.js`: wachtwoordpagina. PBKDF2 (600.000 rondes) opent de sleutel uit `slot.json`; die komt niet-uitleesbaar in IndexedDB.
- `sw.js`: ontsleutelt bestanden onderweg en bewaart ze (versleuteld) voor offline. `V` wordt door `slot.py` ingevuld.
- iPhone: de app op het beginscherm heeft een eigen opslag, dus het wachtwoord moet dáár ingevuld worden.

## Communicatie
Nederlands, kort en direct, eerlijk over wat niet te testen is (echte iPhone, echt racestuur, snelheid op een echte videokaart, geluid op gehoor).
