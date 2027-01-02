# weeto-ui

De gedeelde opmaak van Weeto (ADR 0023 in `wendar-meta`): design tokens,
onderdelen en een voorbeeldpagina. Alleen CSS, een lettertype en
pictogrammen; geen scripts.

## Wat erin staat

| Map | Wat |
|---|---|
| `dist/weeto.css` | Tokens en onderdelen, in lagen: `tokens`, `base`, `layout`, `components`, `utilities` |
| `dist/fonts/` | Figtree Bold (SIL Open Font License 1.1) voor koppen |
| `dist/icons/` | Pictogrammen van Tabler Icons (MIT) die Weeto gebruikt |
| `dist/logo/` | Het logo en het beeldmerk als bestand, voor gebruik buiten de pagina's; regels in `docs/logo.md` |
| `dist/illustraties/` | Illustraties voor het helpcentrum en lege schermen, als SVG in vijf uitsneden |
| `docs/beeldstijl.md` | Stijlboek voor afbeeldingen; `docs/beelden/tekenen.py` tekent de illustraties |
| `examples/index.html` | Alle onderdelen op één pagina, met de HTML zoals je hem gebruikt |
| `examples/shell.html` | De indeling van de app: menu links, op een telefoon een balk bovenaan |
| `examples/guide.html` | Stappen met uitleg ernaast, voor alles waar iemand gegevens naar Weeto brengt |

## Gebruiken

1. Neem een versie over in je repo, in `vendor/weeto-ui/`, met de map
   `dist/` van die tag en een bestand `VERSION`.
2. Link `vendor/weeto-ui/weeto.css` vanaf je eigen site. Het beleid voor
   de browser blijft "alleen eigen bestanden".
3. Gebruik de klassen van de voorbeeldpagina. Je eigen CSS komt na
   `weeto.css` en wint, zonder `!important`, omdat Weeto UI in lagen
   staat.

Klassen beginnen met `w-`, variabelen met `--w-`.

### Onderdelen

Opbouw: `w-stack`, `w-cluster`, `w-grid`, `w-centered` (een klein
formulier in het midden; `w-centered-wide` voor stappen met uitleg), `w-shell` (menu links, inhoud rechts; op een
telefoon een balk bovenaan), `w-page-wide` (een pagina die ruimte nodig
heeft), `w-head` (een kop met wat je daar kunt doen ernaast), `w-links`
(een rij links) en `w-split` (één ding helemaal: links wat het is, rechts
wat erbij hoort).

Onderdelen: `w-card`, `w-button` (`-primary`, `-quiet`, `-danger`,
`-block`, `-small`), `w-field` met `w-label`, `w-input`, `w-hint`,
`w-field-error`, `w-form`, `w-form-row`, `w-or`, `w-alert` (`-success`,
`-warning`, `-error`, ook als foutoverzicht met een lijst), `w-steps`
(met `w-step-done`), `w-check` en `w-fieldset` (keuzerondjes en
vinkjes), `w-empty`, `w-tag`, `w-avatar`, `w-tile` (`-small` voor een
module in een menu of lijst), `w-sidebar`, `w-nav`, `w-menu`, `w-facts`, `w-pairs` (naam en waarde aan de twee einden van een rij), `w-table` (met `w-num`, `w-sort` en `w-negative`), `w-rows`, `w-choice`,
`w-figure` met `w-figure-more`, `w-symbol`, `w-tip`, `w-sum` (met `w-loss`), `w-chart`, `w-ring` met `w-parts`, `w-bars`, `w-card-link`, `w-explain`, `w-guide` (met `-aside`, `-under`, `-questions` en
`-illustration`), `w-howto`, `w-help` (Hulp, rechtsonder). Een knop met `aria-busy="true"` toont dat hij bezig is.

Alles staat in de laag `weeto`; je eigen CSS daarbuiten wint altijd.

### Automatisch aanvullen

Geef elk veld de juiste `autocomplete`: `given-name`, `family-name`,
`email`, en `one-time-code` voor een code uit een e-mail. Zie de
voorbeeldpagina.

## Controles

Bij elke pull request:

```sh
npx --yes csstree-validator@4.0.1 dist/weeto.css
npx --yes csstree-validator@4.0.1 examples/examples.css
npx --yes html-validate@11.29.0 examples/*.html
```
