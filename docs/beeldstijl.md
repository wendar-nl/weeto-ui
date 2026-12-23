# Beeldstijl van Weeto

Dit stijlboek beschrijft hoe afbeeldingen in Weeto eruitzien en hoe je er
een maakt: voor het helpcentrum, de site, lege schermen en uitleg in de
app. Iedereen die een afbeelding maakt, mens of agent, volgt dit
bestand. Zo past een afbeelding van over een jaar bij die van nu.

Waar het merk voor staat, staat in het brandbook (`wendar-meta`,
`docs/merk/weeto.md`). Stand: vastgesteld door de eigenaar op
2026-12-23, na een proef met vier richtingen.

## Het idee: samenkomen via Weeto

Elke afbeelding laat **twee dingen zien die samenkomen via de o van
Weeto**: links een voorwerp, rechts een voorwerp, en daartussen een rechte
dunne lijn met in het midden een kleine witte ring met een zandkleurig
vierkant. Dat is het verhaal van Weeto: de plek waar je zaken bij elkaar
komen. De ring is klein en heeft een betekenis; hij overheerst nooit.

## Waarvoor wel en niet

- **Wel:** uitleg ondersteunen (een helpartikel, een onderwerp, een leeg
  scherm).
- **Niet:** versiering zonder betekenis, tekst in een afbeelding, echte
  schermafbeeldingen (die verouderen), foto's van mensen.
- De tekst ernaast moet ook zonder de afbeelding te volgen zijn.

## Stijl

- Fijne, strakke lijntekening met witte en zandkleurige vlakken, zoals
  een verzorgde technische tekening: precies en rustig, de toon van een
  betrouwbare notaris.
- **Randen:**
  - **apparaten** (telefoon, computer): dikke rand in petrol;
  - **papier en kaarten** (profiel, document, envelop, map): dunne rand
    in inkt;
  - **kleine voorwerpen** (sleutel, potlood, munt): vlak in zand met een
    dunne inktrand.
- Details binnen een voorwerp (vingerafdruk, lijnen op een kaart) in zand.
- **Oker** hooguit één keer per afbeelding, klein, op de plek die ertoe
  doet (een vinkje, een nieuw lid). Mag ook ontbreken.
- Veel lege ruimte; alles staat op één horizontale lijn, in het midden.
- Algemene voorwerpen: een telefoon zonder inkeping of knoppen van een
  bekend merk.
- Geen gezichten; mensen alleen als eenvoudig silhouet.
- Geen tekst, cijfers, logo's of merken. Geen glans, verlopen, schaduw
  of 3D.

## Kleuren

| Rol | Licht | Donker | Gebruik |
|---|---|---|---|
| Achtergrond | `#F2F7F7` | nog vast te stellen | Egaal, heel licht |
| Petrol | `#0B6B74` | | Rand van apparaten, de ring |
| Inkt | `#0F2A33` | | Dunne randen, de verbindingslijn |
| Wit | `#FFFFFF` | | Schermen, kaarten, de ring van binnen |
| Zand | `#C2A27C` | | Kleine voorwerpen, details, het vierkant |
| Oker | `#B07818` | `#E0B65A` | Eén klein accent |

Gemeten in de referentiebeelden: de achtergrond ligt rond `#F2F8F8`; `#F2F7F7` is de waarde om te vragen.

De donkere versies volgen; tot die tijd staat een afbeelding in de
donkere stand op een licht, afgerond vlak.

## Formaten en bestanden

| Waar | Verhouding | Bestand |
|---|---|---|
| Bovenaan een helpartikel | 3:1 | 1800 × 600 px, `…-kop-licht.webp` |
| Onderwerpkaart | 5:2 | 1000 × 400 px, `…-kaart-licht.webp` |
| Leeg scherm in de app | 1:1 | 800 × 800 px, `…-leeg-licht.webp` |

- Maak de afbeelding in 3:1. De kaart (5:2) wordt eruit gesneden: de lege
  ruimte links en rechts valt weg, het onderwerp blijft heel.
- Lever het origineel als PNG of JPEG in een zip-bestand. Een afbeelding
  die in een chat wordt geplakt, wordt vaak verkleind.
- Zet om naar WebP, kwaliteit 88.

### Namen en beschrijving

- **Bestandsnaam:** Nederlands, kleine letters, streepjes, beschrijvend
  naar het onderwerp, daarachter het soort en de stand. Voorbeeld:
  `passkey-aanmelden-met-vingerafdruk-kop-licht.webp`. Niet "Weeto" in de
  naam: het domein zegt dat al.
- **Alt-tekst:** één zin die zegt wat je ziet en waarom het ertoe doet.
  Die lezen zoekmachines, AI en schermlezers. Staat de uitleg al in de
  tekst ernaast, zoals op een onderwerpkaart, dan krijgt de afbeelding
  een lege alt-tekst (`alt=""`).

## De vaste opdracht

Een nieuw onderwerp vraag je in **hetzelfde gesprek** als de
referentiebeelden, of in een nieuw gesprek met de referentiebeelden
erbij. De opdracht is in het Engels, omdat beeldmodellen die het
nauwkeurigst volgen; de gebruiker ziet hem nooit.

```text
Make a new illustration in exactly the style of the attached reference images: a fine, clean line drawing with white and sand surfaces, one object on the left, the straight thin ink line with the small white ring and sand square in the middle, one object on the right.
Subject: [ONDERWERP].
Left: [VOORWERP LINKS].
Right: [VOORWERP RECHTS].
Edges: devices get a thick petrol #0B6B74 edge; paper and cards a thin ink #0F2A33 edge; small objects are sand #C2A27C with a thin ink edge. Details inside objects in sand. At most one small ochre #B07818 accent.
Background #F2F7F7, lots of empty space, 3:1 format. No text, no faces, no logos, no gloss, no shadows.
```

## Werkwijze

1. Maak de afbeelding met de vaste opdracht en de referentiebeelden.
2. De eigenaar kiest: past het bij de referentiebeelden, en zegt het iets
   over de tekst ernaast?
3. Controleer: geen tekst of merk in beeld, alleen de kleuren uit de
   tabel, het verhaal links → ring → rechts.
4. Geef het bestand een naam en een alt-tekst volgens de regels hierboven.
5. Leg het vast in de lijst hieronder.

## Gereedschap

Nu: Nano Banana (Gemini) van Google. In de opdracht staan nooit gegevens
van gebruikers. Het gereedschap mag veranderen; de opdracht en de
referentiebeelden blijven.

## Referentiebeelden en gemaakte afbeeldingen

Geef de referentiebeelden bij elke nieuwe opdracht mee.

| Bestand (in `beelden/`) | Referentie | Alt-tekst | Datum |
|---|---|---|---|
| `passkey-aanmelden-met-vingerafdruk-kop-licht.webp` | ja | Een telefoon met een vingerafdruk, via Weeto verbonden met een sleutel: aanmelden met een passkey. | 2026-12-23 |
| `passkey-aanmelden-met-vingerafdruk-kaart-licht.webp` | | (leeg op een onderwerpkaart) | 2026-12-23 |
| `account-naam-en-e-mailadres-wijzigen-kop-licht.webp` | ja | Een profielkaart, via Weeto verbonden met een potlood: je naam en e-mailadres wijzigen. | 2026-12-23 |
| `account-naam-en-e-mailadres-wijzigen-kaart-licht.webp` | | (leeg op een onderwerpkaart) | 2026-12-23 |

### Hoe de referentiebeelden zijn gemaakt

Eerst een briefing met het brandbook, waarop Gemini vier richtingen
voorstelde; de eigenaar koos de fijne lijntekening. Daarna:

```text
I choose direction 3 (fine ink line, white, straight connecting line). Keep everything exactly the same, with one refinement:
- draw the fingerprint lines in sand #C2A27C instead of ink, so it feels a little warmer;
- keep the phone outline petrol #0B6B74 with a thin ink edge, the screen white, the straight ink connecting line, the small white ring with the sand square in the middle, and the sand key with a thin ink edge.
Same 3:1 format, same empty space.
```

```text
Now make a second illustration in exactly this refined style, with the same composition: an object on the left, the straight thin ink line with the small white ring and sand square in the middle, an object on the right.
Subject: "Your account".
Left: a simple white profile card with a thin petrol edge, showing a round silhouette without a face and two short lines.
Right: a small sand pencil with a thin ink edge.
Same colours, same line weight, same 3:1 format, same amount of empty space. No text.
```

Gemini gaf de profielkaart een dunne inktrand; die versie is gekozen,
waaruit de regel voor randen is ontstaan.
