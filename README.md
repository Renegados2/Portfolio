<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <img src="docs/banner-light.svg" alt="Joan Vila, web developer in Lleida" width="100%">
</picture>

<p align="center">
  <a href="https://joanvila.dev"><b>joanvila.dev</b></a> &nbsp;/&nbsp;
  <a href="https://www.linkedin.com/in/joan-vila-monguia"><b>LinkedIn</b></a> &nbsp;/&nbsp;
  <a href="mailto:joanvila2006@gmail.com"><b>Email</b></a>
</p>

## Hi, I'm Joan

I'm a developer from Lleida. I came to Computer Engineering at UdL after two vocational degrees at Institut Caparrella: first computers and networks (SMX), then web development (DAW), which I finished with highest honours.

## What I've been building

<p>
<a href="https://github.com/Renegados2/ClassTrace"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/classtrace-dark.svg">
  <img src="docs/classtrace-light.svg" alt="ClassTrace: a block puzzle game that switches to Python" width="49%">
</picture></a>
<a href="https://mudae.renega2.com"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/mudae-dark.svg">
  <img src="docs/mudae-light.svg" alt="Mudae Manager: sort your Mudae collection" width="49%">
</picture></a>
</p>

<sub>Mudae Manager's code is <a href="https://github.com/Renegados2/mudae-manager">here</a>.</sub>

| Project | What it is | Built with |
|---|---|---|
| [**Pokedex**](https://github.com/Renegados2/Pokedex) ([live](https://pokedex.joanvila.dev)) | Pixel-art Pokédex on top of the PokeAPI | Angular, Tailwind |
| [**SpotyDAW**](https://github.com/Renegados2/SpotyDAW) | Music player that saves to the browser | Angular, Tailwind |
| [**Chose your Life**](https://github.com/Renegados2/Chose-your-life-CyL) | HackEPS 2025 prototype that ranks Los Angeles neighbourhoods. I processed the data and built part of the front end | Angular, Tailwind, Express |

<details>
<summary><b>Two Java console games from DAW (teams of three)</b></summary>
<br>

- [**Wumpus**](https://github.com/Renegados2/A3P3WumpusProject): Hunt the Wumpus with moving bats, power-ups and mazes loaded from a file. I wrote most of the maze logic.
- [**Castle Defense**](https://github.com/Renegados2/A2P2CastleDefenseProject): three difficulty levels and stackable towers. I reworked enemy movement and attacks.

</details>

## Toolbox

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/stack-dark.svg">
  <img src="docs/stack-light.svg" alt="Technologies: front end, back end and tools" width="100%">
</picture>

## The road so far

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/studies-dark.svg">
  <img src="docs/studies-light.svg" alt="SMX 2022-2024, DAW 2024-2026, Computer Engineering at UdL since 2026" width="100%">
</picture>

**Languages:** Catalan (native), Spanish (native), English (B2 certificate).

---

## This site

The source of [joanvila.dev](https://joanvila.dev): a static portfolio in **English, Catalan and Spanish**, with a light and a black theme, no framework and no dependencies.

```mermaid
flowchart LR
    C["src/content.json<br>texts and projects"] --> B(["build.py"])
    I["src/icons/"] --> B
    J["src/i18n.js"] --> B
    B --> P["public/<br>static pages + sitemap"]
    P --> W(("joanvila.dev<br>Cloudflare Pages"))
```

<details>
<summary><b>Edit and build</b></summary>
<br>

Change the files in `src/`, then run `python build.py` (or `python3`). The generated HTML, `public/i18n.js` and `public/sitemap.xml` are not edited by hand.

| Command | What it does |
|---|---|
| `python build.py` | Writes the pages |
| `python build.py --watch` | Rebuilds on every save |
| `python build.py --check` | Tells you if `public/` is out of date |

- **New project:** add it to `projects` in `content.json`, and its description to the three languages in `strings`. A new technology also needs `src/icons/tech-<name>.svg`.
- **Page for a project:** add `pages.<project id>` with `en`, `ca` and `es`, and `code` to the project.
- `public/styles.css`, `public/theme.js` and `public/404.html` are edited by hand.

To preview, open `public/index.html`.

</details>

<details>
<summary><b>Deploy on Cloudflare Pages</b></summary>
<br>

Connect the repository with no framework preset and no build command, set the output directory to `public`, and add `joanvila.dev` as a custom domain. Then add the site in Google Search Console and submit `sitemap.xml`.

</details>

---

<p align="center">Have a commission in mind? <a href="mailto:joanvila2006@gmail.com">We can talk.</a></p>
