# Raventechniek

Website van Raventechniek (elektrotechniek en bouw), gebouwd met [Hugo](https://gohugo.io/) en via GitHub Actions gepubliceerd op GitHub Pages.

## Lokaal bekijken

```sh
hugo server
```

Open daarna de URL die Hugo toont (eindigt op `/raventechniek/`).

## Waar staat wat

| Wat | Waar |
|---|---|
| Telefoon, e-mail, WhatsApp, werkgebied, KvK/BTW | `hugo.toml` onder `[params]` |
| Teksten homepage (hero, over ons) | `content/_index.md` |
| Diensten (kaart + eigen pagina) | `content/diensten/*.md` |
| Privacyverklaring | `content/privacy.md` |
| Stappen "werkwijze" | `data/werkwijze.yaml` |
| Foto's | `assets/fotos/` (zie hieronder) |
| Iconen | `layouts/_partials/icoon.html` |
| Vormgeving | `assets/css/main.css` |
| Templates | `layouts/` |
| Origineel aangeleverd ontwerp | `referentie/robin-origineel.html` |

Een nieuwe dienst toevoegen: kopieer een bestand in `content/diensten/`, pas titel, `icoon`, `samenvatting`, `description` en `weight` (volgorde) aan.

## Foto's

Zet een jpg in `assets/fotos/`; Hugo snijdt en verkleint hem automatisch. Zolang een foto ontbreekt, staat er een placeholder ("Foto volgt") met de verwachte bestandsnaam.

| Bestand | Verschijnt |
|---|---|
| `robin.jpg` | bij "Over ons" op de homepage (vervangt het bliksemvlak) |
| `project-1.jpg`, `project-2.jpg`, `project-3.jpg` | bij "Ons werk"; titels en extra foto's in `data/projecten.yaml` |
| `<dienst>.jpg`, bijv. `laadpalen.jpg` | bovenaan de dienstpagina (zelfde naam als het bestand in `content/diensten/`) |

De deelafbeelding voor WhatsApp en social media is `static/og.png` (1200×630).

## Zoekmachines

`noindex = true` in `hugo.toml` houdt de preview uit Google. Zet dit op `false` zodra de site op het eigen domein staat.

## Publiceren

Elke push naar `main` bouwt en publiceert de site (`.github/workflows/hugo.yml`). De Hugo-versie staat vast in die workflow.

Voor het publiceren controleert de workflow alle interne links en ankers; bij een kapotte link wordt er niet gepubliceerd. Lokaal draaien:

```sh
hugo --gc --minify && python3 scripts/check-links.py public /raventechniek
```

## Eigen domein (later)

1. Maak `static/CNAME` met daarin het domein, zet `baseURL` in `hugo.toml` op `https://<domein>/` en `noindex` op `false`.
2. Zet bij de DNS-beheerder de A-records van het domein op de GitHub Pages-adressen en `www` als CNAME naar `<account>.github.io`. Laat de MX-records (e-mail) ongemoeid.
3. Stel het domein in onder Settings → Pages en zet "Enforce HTTPS" aan.
