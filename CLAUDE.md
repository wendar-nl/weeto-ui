# Instructies voor agents in deze repo

Dit bestand geldt voor elke AI-agent die in `weeto-ui` werkt. De regels
uit `CLAUDE.md` van de repo `wendar-meta` gelden hier ook; lees die
eerst, samen met ADR 0023 daar.

## Wat deze repo is

De gedeelde opmaak van Weeto: design tokens, onderdelen en een
voorbeeldpagina. De site, het aanmelden en de app nemen een vaste versie
over. Deze repo is **openbaar**.

## Regels van wendar-meta, kort

1. Nooit rechtstreeks op `main`. Werk op een branch en open een pull
   request. Een mens keurt goed en voegt samen.
2. Geen gevoelige informatie: geen wachtwoorden, sleutels, tokens,
   herstelcodes, prijzen of persoonsgegevens. Deze repo is openbaar.
3. Rollen, geen personen.
4. Eén feit, één plek: verwijs naar een ADR en herhaal het besluit niet.
5. Een ADR wijzig je niet achteraf.
6. Kijken vóór bouwen: meld wat je van plan bent.
7. Niets verwijderen zonder akkoord van de eigenaar.
8. Zeg wat je niet weet: bron, meting of aanname.

## Extra regels voor deze repo

9. **Alleen CSS, lettertypes, pictogrammen en de beeldstijl.** Geen
   scripts, en niets dat tijdens een bezoek van elders wordt geladen.
   Afbeeldingen volgen `docs/beeldstijl.md`.
10. **Alles heet `w-…`:** klassen beginnen met `w-`, variabelen met
    `--w-`. Zo botst niets met de eigen regels van een repo.
11. **Elk onderdeel staat op de voorbeeldpagina** (`examples/index.html`),
    met de HTML zoals een repo hem gebruikt. Een onderdeel zonder
    voorbeeld bestaat niet.
12. **Toegankelijk:** WCAG 2.2 niveau AA. Kleur is nooit het enige
    teken; tekst haalt 4,5:1, grote tekst en randen van velden 3:1; elk
    onderdeel werkt met het toetsenbord en heeft een zichtbare focus.
13. **Licht en donker:** elke kleur heeft een waarde voor beide standen.
14. **Elke wijziging staat in `CHANGELOG.md`,** en het nummer volgt ADR
    0048: heel als een repo iets moet aanpassen, midden als er iets bij
    komt of er anders uitziet, laatste als er iets is hersteld.
15. **Zeg wat getest is en wat niet,** in de pull request.

## Taal

| Wat | Taal |
|---|---|
| CSS, namen, toelichting in CSS, commit-onderwerpen | Engels |
| README, CHANGELOG en pull requests | Nederlands |
| Teksten op de voorbeeldpagina | Nederlands |
