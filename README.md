# Buurtlab-data

Vooraf gebouwde **buurtpakketten** voor [Buurtlab](https://rickwol.github.io/buurtlab/). Een pakket bevat per CBS-buurt alles wat Buurtlab anders live ophaalt bij PDOK, RIVM en 3DBAG:

- de buurtgrens (CBS), verblijfsobjecten en panden (BAG), compact en afgerond op ~1 cm;
- energielabels (EP-Online via RIVM);
- kaartlagen: 3DBAG-blokvormen (LoD1.2: footprint + hoogte), BGT-wegen, -paden en -water (geknipt op de buurt, vereenvoudigd op 0,3 m) en de bouwruimte per rastercel uit de bestemmingsplannen.

Buurtlab kijkt bij een import eerst of er een pakket is (`pakketten/<buurtcode>.json`) en valt anders terug op live ophalen. De import zelf (clusteren tot rijen en flats, EV- en trafogegevens, opties) draait altijd in Buurtlab, zodat pakket en live import dezelfde uitkomst geven.

Gemeten bij Lastage (Amsterdam): 1,1 MB pakket (gecomprimeerd verzonden kleiner) en 3 seconden, tegen ongeveer 30 seconden en tientallen MB's live.

## Overige mappen

Gemaakt met de scripts in `buurtlab/tools`; de opbouw staat in de README van `buurtlab`.
- `koppeling/`: trafo per pand en openbare laadpalen, per buurt
- `verbruik/`: per buurt en pand het stroomverbruik, de zonnepanelen, de grote aansluitingen en of er een auto op eigen grond past
- `kabels/`: kabelroutes per station, per buurt, voor de stroom in het 3D-beeld
- `msr_gebieden/`: voedingsgebied per MSR, per gemeente
- `msr/`: MSR's per kaarttegel, alleen voor buurten zonder koppeling
- `gebieden.json`: gemeenten die in de app te kiezen zijn
- `zon/`: kansrijke daken (RVO), per buurt
- `outlook/`: elektrisch vervoer per buurt, jaar en scenario, uit de ElaadNL Outlook Mobiliteit (bestand van 7 december 2026), ingekort. Gepubliceerd met toestemming van ElaadNL. Voor ander gebruik geldt de licentie van ElaadNL (CC BY-NC-ND 4.0)

## Bouwen

Actions → *Buurtpakketten bouwen* → *Run workflow*. De workflow draait de echte import van Buurtlab in headless Chrome, verdeeld over 20 taken waarvan er 5 tegelijk lopen, en legt de pakketten plus `pakketten/index.json` vast. `buurten.json` bepaalt welke gemeenten en buurten gebouwd worden. Al gebouwde buurten worden overgeslagen; opnieuw draaien vult dus aan wat nog ontbrak. Verwijder een pakket om het opnieuw te laten bouwen.

Amsterdam, Almere, Nijmegen en Opsterland staan niet in `buurten.json`. Bouw die lokaal: `python3 tools/bouw_pakketten.py --gemeente GM0363 --app ../buurtlab --uit pakketten`.

De andere gemeenten van het Liander-gebied staan in `buurtlab-data-2`, `-3` en `-4`, omdat GitHub Pages ongeveer 1 GB per site toelaat.

## Bronnen en licenties

BAG, BGT, CBS-wijken en -buurten en bestemmingsplannen: Kadaster/CBS via PDOK. 3DBAG: TU Delft 3D geoinformation (CC BY 4.0). Energielabels: EP-Online (RVO) via RIVM. Kabelroutes: Liander, liggingsgegevens elektriciteitsnetten (CC BY 4.0), vereenvoudigd en alleen de route naar gebouwen. Stroomverbruik en zonnepanelen per pand: geschat uit Liander, Verbruiksdata en Terugleverdata kleine aansluitingen, 2026 (totalen per postcode, geen gegevens per klant). Liander behoudt zijn intellectuele eigendomsrechten op die bestanden. Eigen plek voor een auto: eigen bewerking van de Kadastrale kaart, BGT en BAG (Kadaster via PDOK). Verbruik van grote aansluitingen: per buurt uit de Energiegebiedsprofielen van de netbeheerders (data.partnersinenergie.nl), per gebouw geschat met CBS-cijfers; soort gebruiker uit Overture Maps (Places) en TOP10NL (Kadaster via PDOK). Zonnepanelen op grote daken zonder woning: geteld op luchtfoto's van Beeldmateriaal Nederland, 2025 en 2026, via PDOK (CC BY 4.0). Pakketten zijn een bewerking; vermeld de bronnen bij hergebruik.
