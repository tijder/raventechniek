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
| Telefoon, e-mail, slogan, KvK/BTW | `hugo.toml` onder `[params]` |
| Teksten homepage (hero, over ons) | `content/_index.md` |
| Diensten (kaart + eigen pagina) | `content/diensten/*.md` |
| Stappen "werkwijze" | `data/werkwijze.yaml` |
| Vormgeving | `assets/css/main.css` |
| Templates | `layouts/` |
| Origineel aangeleverd ontwerp | `referentie/robin-origineel.html` |

Een nieuwe dienst toevoegen: kopieer een bestand in `content/diensten/`, pas titel, `icoon`, `samenvatting`, `description` en `weight` (volgorde) aan.

## Publiceren

Elke push naar `main` bouwt en publiceert de site (`.github/workflows/hugo.yml`). De Hugo-versie staat vast in die workflow.

## Eigen domein (later)

1. Maak `static/CNAME` met daarin het domein en zet `baseURL` in `hugo.toml` op `https://<domein>/`.
2. Zet bij de DNS-beheerder de A-records van het domein op de GitHub Pages-adressen en `www` als CNAME naar `<account>.github.io`. Laat de MX-records (e-mail) ongemoeid.
3. Stel het domein in onder Settings → Pages en zet "Enforce HTTPS" aan.
