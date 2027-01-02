# Wijzigingen

## 4.2.0

- Opbouw van een pagina, voor elke module (`wendar-meta`, ADR 0053 en
  ADR 0066): `w-page-wide` (een pagina die ruimte nodig heeft), `w-head`
  (een kop met wat je daar kunt doen ernaast), `w-links` (een rij links)
  en `w-split` (één ding helemaal: links wat het is, rechts wat erbij
  hoort).
- `w-pairs`: naam en waarde aan de twee einden van een rij.
- `--w-width-wide` erbij. Verder verandert er niets; wie dit niet
  gebruikt, hoeft niets te doen.

## 4.1.0

- Icoon `cash` erbij, voor *Overig* in de som van een belegging
  (`wendar-meta`, ADR 0049). Verder verandert er niets.

## 4.0.0

- **Het blauw van grafieken en symbolen is helderder**, in de lichte
  stand. Het paars van een tweede deel is iets lichter, zodat de twee uit
  elkaar blijven. De donkere stand houdt zijn kleuren.
- De lijn van een grafiek is iets dikker en het balletje groter.
- `w-figure-more`: kleinere cijfers onder een groot bedrag.

## 3.0.0

- **Grafieken en symbolen bij cijfers zijn blauw** in plaats van zand
  (`wendar-meta`, ADR 0047). `--w-color-figure` heeft een andere waarde;
  wie die gebruikt, hoeft niets te doen.
- Zes kleuren voor de delen van een geheel: `--w-color-part-1` tot en
  met `-4`, `-rest` en `-none`, licht en donker.
- `w-ring`: een ring met het belangrijkste cijfer in het midden.
  `w-parts`: de delen als lijst. `w-bars`: bedragen vergelijken met
  liggende balken, die altijd passen.
- Het logo, de illustraties, `--w-color-sand` en `--w-color-gold`
  veranderen niet.

## 2.0.0

- **Tabellen zien er anders uit** (`wendar-meta`, ADR 0043). De koppen
  zijn groter en vet en staan op een lichte band. De naam van een rij is
  gewone tekst.
- Tabellen kunnen meer: sorteren via de kop (`w-sort`), een totaal in
  `tfoot` en een lichte achtergrond onder de muis.
- `w-rows`: dezelfde gegevens als lijst, voor een telefoon. Met
  `w-only-wide` en `w-only-narrow` kies je wat waar te zien is.
- `w-choice`: kiezen tussen weergaven, zoals kaarten en een tabel.
- Pictogrammen erbij: `arrow-down`, `arrow-up` en `table`.
- **Overstappen:** een laatste rij met een totaal hoort in `tfoot`.

## 1.10.0

- `w-loss` voor een regel in `w-sum`: een resultaat onder nul is rood
  (`wendar-meta`, ADR 0041).
- Pictogram erbij: `external-link`, voor een link naar een andere site.
- Bestaande schermen veranderen niet.

## 1.9.0

- Cijfers (`wendar-meta`, ADR 0040): een groot bedrag (`w-figure`), een
  som met symbolen (`w-sum`, `w-symbol`), een grafiek zonder script
  (`w-chart`), uitleg bij een woord als je erover gaat (`w-tip`) en een
  kaart die één link is (`w-card-link`).
- Twee kleuren voor cijfers, `--w-color-figure` en
  `--w-color-figure-quiet`. Ze halen 3:1 op een kaart, licht en donker.
- Pictogrammen erbij: `calendar`, `chart-line`, `coin-euro`, `history`,
  `receipt`, `stack-2`, `trending-up` en `trending-down`.
- Bestaande schermen veranderen niet.

## 1.8.0

- Een vijfde uitsnede van elke illustratie, `-klein` (31:14): voor een
  kleine afbeelding naast een titel, op een witte kaart. Met een iets
  sterkere achtergrond en ruimte links en rechts. Voor het helpcentrum
  (`wendar-meta`, ADR 0038).
- Bestaande schermen veranderen niet.

## 1.7.0

- Hulp op een vaste plek: `w-help`, een knop rechtsonder op elke pagina
  (`wendar-meta`, ADR 0036). De pagina houdt onderaan ruimte vrij.
- Een vierde uitsnede van elke illustratie, `-stap`: gelijk aan `-kaart`
  maar op de kleur van een kaart (wit, of donker in de donkere stand).
  Voor een illustratie op een zachte achtergrond, zoals in `w-guide`.
- `w-howto` kan ook in een stap staan, met een lijn erboven.
- Bestaande schermen veranderen niet.

## 1.6.0

- Stappen met uitleg: `w-guide` zet één stap links en "Wat gebeurt er?"
  rechts. Op een telefoon klapt de uitleg in onder de stap. Met
  `w-centered-wide` voor de breedte en `w-howto` voor de korte uitleg
  hoe iets bij een ander bedrijf gaat (`wendar-meta`, ADR 0035).
  Voorbeeld: `examples/guide.html`.
- De maten zijn die van een nieuw account in `wendar-auth`, dat later op
  dit onderdeel overgaat. Bestaande schermen veranderen niet.

## 1.5.0

- Een kleine tegel, `w-tile-small`, als herkenning van een module in een
  menu of een lijst. In het menu keert de tegel om op de pagina waar je
  bent. De regel wanneer je hem gebruikt, staat in het brandbook
  (`wendar-meta`, `docs/merk/weeto.md`).
- Het pictogram `chevron-right`, voor een regel die naar een volgende
  pagina gaat (Tabler Icons, MIT).
- Bestaande schermen veranderen niet: niemand gebruikte al een tegel in
  een menu.

## 1.4.0

- Een icoon voor het beginscherm van een telefoon:
  `dist/logo/beginscherm-icoon.png`, 180 × 180 pixels, gemaakt uit
  `beeldmerk-app.svg`. Safari op een iPhone gebruikt geen SVG voor het
  beginscherm. Met een regel in `docs/logo.md` en op de
  voorbeeldpagina. Bestaande schermen veranderen niet.

## 1.3.1

- Elke uitsnede van een illustratie staat nu in het midden van wat er
  getekend is, niet meer in het midden van de ring. Vooral op een leeg
  scherm (uitsnede leeg) was de marge links veel kleiner dan rechts. De
  uitsnede leeg laat ook meer ruimte rond de tekening. Dezelfde
  bestanden en namen; geen ander onderdeel verandert.

## 1.3.0

- Negen illustraties voor het helpcentrum en lege schermen in
  `dist/illustraties/`, als SVG in drie uitsneden (kop, kaart, leeg). Ze
  volgen zelf de lichte en donkere stand. Met een rij op de
  voorbeeldpagina. Bestaande schermen veranderen niet.

## 1.2.0

- Het logo en het beeldmerk als losse bestanden in `dist/logo/`: licht,
  donker, wit op petrol, en het beeldmerk voor een app of tabblad. Met
  regels in `docs/logo.md` en een rij op de voorbeeldpagina. Bestaande
  schermen veranderen niet.

## 1.1.0

- Vier pictogrammen erbij, voor een menu dat in te klappen is en een
  overzicht: `layout-sidebar-left-collapse`, `layout-sidebar-left-expand`,
  `layout-grid` en `layout-dashboard` (Tabler Icons, MIT). Bestaande
  schermen veranderen niet.

## 1.0.1

- Knoppen knipperen niet meer kort grijs bij het laden van een pagina. De
  kleuren van een knop gaan nu alleen geleidelijk over als de muis erop
  komt; als de muis weggaat, wisselen ze meteen terug.

## 1.0.0

- Eerste versie: tokens voor licht en donker, de onderdelen van de site,
  het aanmelden en de app, en de voorbeeldpagina.
