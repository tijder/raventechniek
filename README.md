# Website Raventechniek

Dit is de website van Raventechniek. Hieronder staat hoe je zelf teksten, gegevens en foto's aanpast. Je hebt er alleen een browser voor nodig.

- **Website (preview):** https://tijder.github.io/raventechniek/
- **Bestanden:** https://github.com/tijder/raventechniek

## Wat je nodig hebt

1. Een gratis account op [github.com](https://github.com/signup).
2. Toegang tot deze repository. Geef je gebruikersnaam door aan Gerben; hij nodigt je uit. Je krijgt een mail waarin je de uitnodiging accepteert.

## Zo werkt aanpassen

Elke wijziging gaat op dezelfde manier:

1. Open het bestand op GitHub (de links staan hieronder).
2. Klik rechtsboven op het **potlood** (Edit this file).
3. Pas de tekst aan.
4. Klik op de groene knop **Commit changes…**, typ kort wat je hebt veranderd en klik nogmaals op **Commit changes**.
5. Wacht ongeveer een minuut en ververs de website. Je wijziging staat erop.

Drie regels om fouten te voorkomen:

- **Laat aanhalingstekens staan.** Verander alleen de tekst *tussen* de `"..."`.
- **Laat de regels met `---` staan.** Die scheiden de instellingen bovenaan van de tekst eronder.
- **Verander geen woorden vóór een dubbele punt of is-teken**, zoals `title:` of `telefoon =`. Alleen wat erachter staat.

## Wat staat waar

| Wat wil je aanpassen? | Bestand |
|---|---|
| Telefoonnummer, e-mail, WhatsApp, werkgebied, KvK en BTW | [`hugo.toml`](hugo.toml) |
| Teksten op de homepage | [`content/_index.md`](content/_index.md) |
| Een dienst | de map [`content/diensten`](content/diensten) |
| De vier stappen van "Onze werkwijze" | [`data/werkwijze.yaml`](data/werkwijze.yaml) |
| Titels bij de foto's van "Ons werk" | [`data/projecten.yaml`](data/projecten.yaml) |
| Privacyverklaring | [`content/privacy.md`](content/privacy.md) |
| Foto's | de map [`assets/fotos`](assets/fotos) |

### Contactgegevens, KvK en BTW

Open [`hugo.toml`](hugo.toml). Onder `[params]` staan onder andere:

```toml
telefoon = "06 38349200"
telefoonLink = "+31638349200"
email = "robin123raven@gmail.com"
whatsapp = "31638349200"
werkgebied = "Bussum en het Gooi"
kvk = ""
btw = ""
```

- Verander je je telefoonnummer, pas dan alle drie aan: `telefoon` (zoals het op de site staat), `telefoonLink` (met `+31`, zonder spaties) en `whatsapp` (met `31`, zonder plus).
- Vul bij `kvk` en `btw` je nummers in tussen de aanhalingstekens. Ze verschijnen dan vanzelf onderaan elke pagina.
- Een gegeven dat je leeg laat (`""`) wordt niet getoond.

### Teksten op de homepage

Open [`content/_index.md`](content/_index.md).

- Bovenaan, tussen de `---`-regels, staan de korte teksten: de kop, de knoppen en de lijstjes met vinkjes.
- Onder de tweede `---` staat de tekst van "Over Raventechniek". Een lege regel begint een nieuwe alinea.

### Een dienst aanpassen

Open de map [`content/diensten`](content/diensten) en kies de dienst, bijvoorbeeld `laadpalen.md`.

Bovenaan staan de instellingen:

```yaml
title: "Laadpalen"
icoon: "stekker"
weight: 70
samenvatting: "Advies en vakkundige installatie van laadpalen voor thuis..."
description: "Laadpaal thuis laten installeren? ..."
```

| Regel | Betekenis |
|---|---|
| `title` | Naam van de dienst |
| `icoon` | Het icoon op de kaart. Kies uit: `bliksem`, `huis`, `storing`, `lamp`, `kast`, `schild`, `stekker`, `batterij`, `zon` |
| `weight` | Volgorde: een lager getal staat eerder |
| `samenvatting` | Korte tekst op de kaart en onder de titel |
| `description` | De tekst die Google onder de link toont |

Daaronder staat de tekst van de pagina. Zo maak je die op:

```markdown
Een gewone alinea.

## Een tussenkop

- Een punt in een lijst
- Nog een punt
```

Wil je de bel- en WhatsApp-knop direct bovenaan een dienstpagina, zoals bij storingen? Zet dan bij de instellingen een regel `belknop: true`.

### Een dienst toevoegen of verwijderen

**Toevoegen:** open een bestaande dienst, kopieer de hele inhoud, ga terug naar de map [`content/diensten`](content/diensten) en kies **Add file → Create new file**. Geef het bestand een naam in kleine letters zonder spaties die eindigt op `.md`, bijvoorbeeld `domotica.md`. Plak de inhoud en pas alles aan. De naam van het bestand wordt het webadres.

**Verwijderen:** open het bestand, klik rechtsboven op de drie puntjes en kies **Delete file**.

### Foto's plaatsen

Waar een foto ontbreekt, toont de site een grijs vak met "Foto volgt" en de bestandsnaam die er verwacht wordt. Zodra je een foto met precies die naam uploadt, verschijnt hij. De site snijdt en verkleint de foto zelf.

| Bestandsnaam | Waar komt de foto |
|---|---|
| `robin.jpg` | Bij "Over Raventechniek" op de homepage |
| `project-1.jpg`, `project-2.jpg`, `project-3.jpg` | Bij "Ons werk" op de homepage |
| de naam van de dienst, bijvoorbeeld `laadpalen.jpg` | Bovenaan die dienstpagina |

Uploaden:

1. Geef de foto op je computer of telefoon de juiste naam. Alleen kleine letters, en het moet een **.jpg** zijn (niet `.JPG`, `.jpeg` of `.png`).
2. Open de map [`assets/fotos`](assets/fotos).
3. Kies **Add file → Upload files**, sleep de foto erin en klik op **Commit changes**.

Tips:

- Liggende foto's werken het best; de site snijdt ze bij tot een liggend formaat. Alleen `robin.jpg` wordt staand getoond.
- Foto's rechtstreeks van je telefoon zijn prima.
- Vraag toestemming voordat je een foto plaatst waarop een klant, een huis of een kenteken herkenbaar is.

Een titel onder een projectfoto zet je in [`data/projecten.yaml`](data/projecten.yaml), tussen de aanhalingstekens achter `titel:`. Voor een vierde foto kopieer je twee regels en maak je er `project-4` van.

### Privacyverklaring

De tekst in [`content/privacy.md`](content/privacy.md) is een concept. Lees hem na en pas aan wat niet klopt met hoe je werkt.

## Controleren of het gelukt is

Bovenaan de repository staat het tabblad [**Actions**](https://github.com/tijder/raventechniek/actions). Daar zie je per wijziging:

- **Groen vinkje:** de wijziging staat op de website.
- **Oranje rondje:** de site wordt nog bijgewerkt, even wachten.
- **Rood kruis:** er is iets misgegaan. De website blijft dan staan zoals hij was; er gaat niets stuk.

Bij een rood kruis is het bijna altijd een van deze dingen:

- een aanhalingsteken dat is weggevallen;
- een `---`-regel die is weggehaald;
- een icoonnaam die niet in de lijst hierboven staat;
- een link naar een pagina die niet (meer) bestaat.

Herstel de fout op dezelfde manier als je de wijziging maakte. Kom je er niet uit, stuur Gerben dan een bericht; elke eerdere versie is terug te halen.

---

## Technische details (voor de beheerder)

De site is gebouwd met [Hugo](https://gohugo.io/) en wordt door GitHub Actions gepubliceerd op GitHub Pages.

### Lokaal bekijken

```sh
hugo server
```

Open daarna de URL die Hugo toont (eindigt op `/raventechniek/`).

### Structuur

| Wat | Waar |
|---|---|
| Templates | `layouts/` |
| Iconen | `layouts/_partials/icoon.html` |
| Vormgeving | `assets/css/main.css` |
| Script (menu, formulier) | `assets/js/main.js` |
| Lettertype Inter, zelf gehost | `static/fonts/` |
| Deelafbeelding voor WhatsApp en social (1200×630) | `static/og.png` |
| Origineel aangeleverd ontwerp | `referentie/robin-origineel.html` |

### Publiceren

Elke push naar `main` bouwt en publiceert de site (`.github/workflows/hugo.yml`). De Hugo-versie staat vast in die workflow. De build stopt bij waarschuwingen (`--panicOnWarning`).

Voor het publiceren controleert de workflow alle interne links en ankers; bij een kapotte link wordt er niet gepubliceerd. Lokaal draaien:

```sh
hugo --gc --minify && python3 scripts/check-links.py public /raventechniek
```

### Zoekmachines

`noindex = true` in `hugo.toml` houdt de preview uit Google. Zet dit op `false` zodra de site op het eigen domein staat.

### Eigen domein (later)

1. Maak `static/CNAME` met daarin het domein, zet `baseURL` in `hugo.toml` op `https://<domein>/` en `noindex` op `false`.
2. Zet bij de DNS-beheerder de A-records van het domein op de GitHub Pages-adressen en `www` als CNAME naar `<account>.github.io`. Laat de MX-records (e-mail) ongemoeid.
3. Stel het domein in onder Settings → Pages en zet "Enforce HTTPS" aan.
