# Logo van Weeto

Het logo is het woord **weeto** in kleine letters. De laatste letter, de
**o**, is het beeldmerk: een ring in petrol met een vierkant in zand.
Waar het merk voor staat, staat in het brandbook (`wendar-meta`,
`docs/merk/weeto.md`).

## Welk bestand waar

| Bestand | Gebruik |
|---|---|
| `dist/logo/weeto-logo-licht.svg` | Op een lichte achtergrond. De standaard. |
| `dist/logo/weeto-logo-donker.svg` | Op een donkere achtergrond. |
| `dist/logo/weeto-logo-wit.svg` | Op een vlak in petrol. |
| `dist/logo/beeldmerk-licht.svg` | Alleen de ring, waar weinig ruimte is, op licht. |
| `dist/logo/beeldmerk-donker.svg` | Idem, op donker. |
| `dist/logo/beeldmerk-app.svg` | Pictogram van een app of tabblad: de ring in wit op een afgerond vlak in petrol. |
| `dist/logo/beginscherm-icoon.png` | Icoon op het beginscherm van een telefoon (`apple-touch-icon`), 180 × 180 pixels. Het vlak loopt tot de rand: de telefoon rondt de hoeken zelf af. |

Op een pagina van Weeto zelf gebruik je niet deze bestanden, maar de
inline SVG met de klasse `w-logo` van de voorbeeldpagina. Die volgt
vanzelf de lichte en donkere stand.

## Regels

- **Vrije ruimte:** hou rondom het logo minstens zoveel ruimte vrij als
  de **helft van de hoogte van de ring**. Daarbinnen geen tekst, rand of
  andere afbeelding.
- **Minimale maat:** het woordlogo minstens **80 px breed** op een
  scherm en **25 mm** in druk. Het beeldmerk minstens **16 px**.
- **Kleuren:** alleen de varianten hierboven. Het vierkant blijft altijd
  zand.
- **Achtergrond:** een egaal vlak. Geen foto of drukke afbeelding achter
  het logo.

## Niet doen

- Het logo uitrekken, scheef zetten of draaien.
- Andere kleuren geven, ook niet "in huisstijl" van een ander.
- Een schaduw, rand, gloed of verloop toevoegen.
- Letters vervangen of het woord in hoofdletters zetten.
- De ring los gebruiken als versiering, of iets anders in de ring zetten.
- Het logo in een zin gebruiken in plaats van het woord Weeto.

## Bron

Het icoon voor het beginscherm is `beeldmerk-app.svg` zonder afgeronde
hoeken, als PNG gemaakt met:

```sh
sed 's/ rx="112"//' dist/logo/beeldmerk-app.svg \
  | rsvg-convert -w 180 -h 180 -b "#0B6B74" -o dist/logo/beginscherm-icoon.png
```


Het ontwerp is "Logo definitief" in het canvas *Weeto – ontwerprichtingen*
(2026-12-19). De bestanden hier zijn daaruit gemaakt, met dezelfde
vormen; de kleuren komen uit `dist/weeto.css`.
