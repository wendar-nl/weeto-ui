# Beeldstijl van Weeto

Dit stijlboek beschrijft hoe afbeeldingen in Weeto eruitzien en hoe je er
een maakt: voor het helpcentrum, de site, lege schermen en uitleg in de
app. Iedereen die een afbeelding maakt, mens of agent, volgt dit
bestand. Zo past een afbeelding van over een jaar bij die van nu.

Stand: **concept**. De steunkleur is oker (gekozen 2026-12-23). Het
eerste referentiebeeld is goedgekeurd op 2026-12-23.

## Waarvoor wel en niet

- **Wel:** uitleg ondersteunen (een helpartikel, een stap, een leeg
  scherm), een onderwerp herkenbaar maken.
- **Niet:** versiering zonder betekenis, tekst in een afbeelding,
  echte schermafbeeldingen (die verouderen bij elke wijziging), foto's
  van mensen.
- De tekst ernaast moet ook zonder de afbeelding te volgen zijn.

## Kleuren

| Rol | Licht | Donker | Gebruik |
|---|---|---|---|
| Petrol | `#0B6B74` | `#0B6B74` (vlakken), `#4FB3BC` (alleen dunne lijnen) | Hoofdkleur: de belangrijkste vorm |
| Zand | `#C2A27C` | `#C2A27C` | Klein accent |
| Oker (steunkleur) | `#B07818` | `#E0B65A` | Eén accent per afbeelding, spaarzaam |
| Vlak | `#E3F0F1` | `#16303A` | Achtergrond van de afbeelding |
| Inkt | `#0F2A33` | `#E6EEF0` | Fijne lijnen, alleen waar nodig |

Niet meer kleuren dan deze. Geen verlopen, geen glans, geen schaduwen.

## Stijl in woorden

- Strakke, vlakke illustratie: rustig, precies en eerlijk, zoals de toon
  van Weeto (een betrouwbare notaris).
- Eenvoudige geometrische vormen met **rechte, schone randen** en
  afgeronde hoeken, zoals de onderdelen in `weeto-ui`. Geen glans,
  diepte of effecten: dat oogt als AI. Strak is niet hetzelfde als
  glad; hou het sober.
- Voorwerpen zijn **algemeen**: een telefoon zonder inkeping of knoppen
  van een bekend merk.
- Veel lege ruimte. Eén onderwerp per afbeelding, hooguit drie
  voorwerpen.
- Voorwerpen, geen mensen. Is een mens nodig, dan alleen een hand of een
  silhouet zonder gezicht.
- Geen tekst, cijfers, logo's of herkenbare merken (ook geen telefoon
  van een bekend merk).

## Formaten

| Waar | Verhouding | Grootte |
|---|---|---|
| Bovenaan een helpartikel | 3:1 | 1800 × 600 px |
| Onderwerpkaart | 5:2 | 1000 × 400 px |
| Leeg scherm in de app | 1:1 | 800 × 800 px |

Lever WebP of PNG. Maak voor de donkere stand een tweede versie met de
donkere kleuren uit de tabel.

## De vaste opdracht

Gebruik deze opdracht en vervang alleen wat tussen haken staat. Hij is in
het Engels omdat beeldmodellen Engelse opdrachten het nauwkeurigst
volgen; de gebruiker ziet hem nooit. Plak hem in Gemini of Google AI
Studio. Geef bij elke opdracht de
goedgekeurde referentiebeelden mee (zie onder), zodra die er zijn.

```text
Flat editorial illustration for a calm, trustworthy Dutch household app.
Subject: [ONDERWERP, één zin].
Composition: [VERHOUDING], one clear subject, at most three objects,
lots of empty space, centred, nothing touching the edges.
Style: clean, minimal flat vector illustration; simple geometric shapes
with straight, crisp edges and softly rounded corners; generic objects
(a phone without a notch or brand features); no outlines except a few
thin ink lines where needed; no gradients, no gloss, no shadows, no 3D,
no texture, no paper effect.
Colours, only these: background #E3F0F1; main shape petrol #0B6B74;
small accent sand #C2A27C; one small accent ochre #B07818; thin lines
#0F2A33. Petrol and the background cover most of the image; sand and
ochre stay small.
No people's faces, no text, no letters, no numbers, no logos, no brands.
Match the style of the reference images exactly.
```

Voor de donkere stand: vraag in hetzelfde gesprek om dezelfde
afbeelding met achtergrond `#16303A`, het grote vlak diep petrol
`#0B6B74`, lichte vlakken `#E6EEF0`, oker `#E0B65A` en lijnen
`#0E1F25`. Een licht petrol vlak (`#4FB3BC`) bleek te fel.

## Werkwijze

1. Maak de afbeelding met de vaste opdracht en de referentiebeelden.
2. Kies met twee mensen of met de eigenaar: past het bij de
   referentiebeelden, en zegt het iets over de tekst ernaast?
3. Controleer: geen tekst of merk in beeld, alleen de kleuren uit de
   tabel, de belangrijkste vorm haalt 3:1 tegen de achtergrond.
4. Schrijf een korte beschrijving voor schermlezers, of markeer de
   afbeelding als versiering als de tekst ernaast alles al zegt.
5. Leg de afbeelding vast in de lijst hieronder, met de opdracht.

## Gereedschap

- Nu: Nano Banana 2 (Gemini 3.1 Flash Image) van Google. In de opdracht
  staan nooit gegevens van gebruikers of persoonsgegevens.
- Het gereedschap mag veranderen; de opdracht en de referentiebeelden
  blijven.

## Referentiebeelden

Geef deze bij elke nieuwe opdracht mee. Een afbeelding wordt pas
referentiebeeld als de eigenaar hem goedkeurt.

| Bestand | Waarom een voorbeeld |
|---|---|
| `beelden/passkey-licht.webp` | De eerste goedgekeurde afbeelding (2026-12-23): strak, één groot vlak in petrol, het belangrijkste voorwerp licht zodat het opvalt, oker klein, geen schaduw. |
| `beelden/passkey-donker.webp` | Dezelfde in de donkere stand: het vlak blijft diep petrol (een licht petrol vlak wordt te fel), het scherm licht, oker lichter. |

## Gemaakte afbeeldingen

| Bestand | Waar | Onderwerp | Datum |
|---|---|---|---|
| `beelden/passkey-licht.webp` | Helpartikel "Wat is een passkey?" | Telefoon met vingerafdruk en sleutel, lichte stand | 2026-12-23 |
| `beelden/passkey-donker.webp` | Idem | Idem, donkere stand | 2026-12-23 |

### Hoe `passkey-licht.webp` is gemaakt

Eerst de vaste opdracht, met als onderwerp: *a smartphone lying on a
table, its screen showing a large fingerprint, with a small key resting
beside it*, verhouding 3:1. Daarna, in hetzelfde gesprek:

```text
Keep the composition and style exactly the same, but:
- make the phone screen white #FFFFFF with the fingerprint in petrol #0B6B74, so the phone stands out clearly from the petrol block;
- make the key ochre #B07818;
- remove all shadows;
- make the petrol block about 20% smaller.
```
