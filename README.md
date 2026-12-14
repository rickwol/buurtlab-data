# Buurtlab-data

Vooraf gebouwde **buurtpakketten** voor [Buurtlab](https://rickwol.github.io/buurtlab/). Een pakket bevat per CBS-buurt alles wat Buurtlab anders live ophaalt bij PDOK, RIVM en 3DBAG:

- de buurtgrens (CBS), verblijfsobjecten en panden (BAG), compact en afgerond op ~1 cm;
- energielabels (EP-Online via RIVM);
- kaartlagen: 3DBAG-blokvormen (LoD1.2: footprint + hoogte), BGT-wegen, -paden en -water (geknipt op de buurt, vereenvoudigd op 0,3 m) en de bouwruimte per rastercel uit de bestemmingsplannen.

Buurtlab kijkt bij een import eerst of er een pakket is (`pakketten/<buurtcode>.json`) en valt anders terug op live ophalen. De import zelf (clusteren tot rijen en flats, EV- en trafogegevens, opties) draait altijd in Buurtlab, zodat pakket en live import dezelfde uitkomst geven.

Gemeten bij Lastage (Amsterdam): 1,1 MB pakket (gecomprimeerd verzonden kleiner) en 3 seconden, tegen ongeveer 30 seconden en tientallen MB's live.

## Bouwen

Actions → *Buurtpakketten bouwen* → *Run workflow*, met een CBS-gemeentecode (Amsterdam: `GM0363`). De workflow draait de echte import van Buurtlab in headless Chrome, verdeeld over 8 parallelle taken, en legt de pakketten plus `pakketten/index.json` vast. Al gebouwde buurten worden overgeslagen; opnieuw draaien vult dus aan wat nog ontbrak. Verwijder een pakket om het opnieuw te laten bouwen.

Lokaal: `python3 tools/bouw_pakketten.py --gemeente GM0363 --app ../buurtlab --uit pakketten`.

## Bronnen en licenties

BAG, BGT, CBS-wijken en -buurten en bestemmingsplannen: Kadaster/CBS via PDOK. 3DBAG: TU Delft 3D geoinformation (CC BY 4.0). Energielabels: EP-Online (RVO) via RIVM. Pakketten zijn een bewerking; vermeld de bronnen bij hergebruik.

Hogeschool van Amsterdam, Centre of Expertise City Net Zero.
