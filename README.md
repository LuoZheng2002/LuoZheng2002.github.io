# Zheng Luo's personal website

The site uses Astro and MDX. Edit the writing in `src/content/`; reusable components handle HTML structure and styling. The site builds to static HTML for GitHub Pages.

## Run and preview

Use Node 24 (also specified in `.nvmrc`).

```bash
npm install
npm run dev
```

Open the local address printed by Astro. Changes to content appear in the preview automatically.

Before publishing:

```bash
npm run check
npm run build
npm run verify
```

`npm run preview` serves the production build. Verification requires Python 3 and checks local links, anchors, preserved page routes, and copied public assets. `python3 scripts/verify-site.py --source` checks imports, assets, and route source files without installing packages.

## Where to edit

| Content | File or folder |
| --- | --- |
| Homepage order | `src/pages/index.mdx` |
| Biography and contact buttons | `src/content/home/hero.mdx` |
| Research introduction | `src/content/home/research.mdx` |
| Research continuation at the bottom | `src/content/home/research-continued.mdx` |
| Publication order | `src/content/home/publications.mdx` |
| Individual publications | `src/content/publications/` |
| News order / individual entries | `src/content/home/news.mdx` / `src/content/news/` |
| Project order / hobby order | `src/content/home/projects.mdx` / `src/content/home/hobbies.mdx` |
| Individual projects / hobbies | `src/content/projects/` / `src/content/hobbies/` |
| Skills / transcript links | `src/content/home/skills.mdx` / `src/content/home/transcripts.mdx` |
| Standalone pages | `src/pages/<page-name>/index.md` |
| Earlier proposal draft | `src/content/pages/proposal-draft.mdx` |
| PDFs, pictures, GIFs, and downloadable files | `public/` |
| Component implementations | `src/components/` |
| Shared page structure / styles | `src/layouts/` / `src/styles/site.css` |

Root-level manuscripts and the research-interest draft are retained as working documents. They are not the published content source.

## Write paragraphs and blocks

Keep the imports at the top of an MDX file. Put ordinary Markdown between component tags, with a blank line on each side of the writing.

```mdx
import Section from "../../components/Section.astro";

<Section id="research" title="Research Interest">

My first paragraph, with **bold text** and a [link](https://example.com).

My second paragraph.

</Section>
```

The component supplies the section heading, spacing, and navigation anchor. Change its `title` to change the displayed heading. Use unique `id` values; existing navigation links depend on the current IDs.

For most edits, copy the pattern in a neighboring file. Imports in the examples below use the path for files inside `src/content/<folder>/`.

## Adjust sizes when needed

Components have defaults. Add properties only when you want an override. Sizes are quoted CSS values such as `"640px"`, `"50vw"`, `"100%"`, or `"1.1rem"`. Widths on images and videos are capped at their available container width; fixed heights remain fixed, so an aspect ratio is usually more convenient on phones.

```mdx
import Video from "../../components/Video.astro";
import Image from "../../components/Image.astro";
import Text from "../../components/Text.astro";

<Video
  src="https://www.youtube.com/embed/zd16g53LavQ"
  title="Game Trailer"
  width="640px"
  aspectRatio="16 / 9"
  caption="Game Trailer"
/>

<Image
  src="/gifs/fyrox.gif"
  alt="Fyrox game engine physics test"
  width="500px"
/>

<Text fontSize="18px" align="center">

A paragraph with a custom font size and alignment.

</Text>
```

Use YouTube **embed** URLs (`https://www.youtube.com/embed/VIDEO_ID`), rather than watch-page URLs. Always supply a descriptive video `title` and image `alt` text.

| Component | Editable properties |
| --- | --- |
| `Section` | `id`, `title`, `width`, `fontSize`, `titleSize`, `variant` |
| `Project` | `title`, `fontSize`, `titleSize` |
| `NewsItem` | `title`, `date` (`YYYY-MM-DD`), `fontSize`, `titleSize` |
| `Publication` | Existing metadata fields, plus `imageWidth`, `fontSize`, `titleSize` |
| `Video` | `src`, `title`, `width`, `height`, `aspectRatio`, `caption` |
| `Image` | `src`, `alt`, `width`, `height`, `fit`, `caption` |
| `Text` | `fontSize`, `align`, `width` |
| `MediaRow` | `variant="videos"` (default) or `variant="images"` |
| `Details` | `title`, optional `id`, optional `boxed` |
| `Download` | `href`; put the link's label between the tags |
| `SkillGroup` | `title`, `items` |

`Section` variants are `text` (default), `papers`, `news`, `projects`, `resources`, and `skills`. These choose the existing layout for the section's contents. `fontSize` controls body text; `titleSize` controls the component's heading.

To add news, copy `src/content/news/spinning-apples.mdx`, edit its title, date, media, and paragraphs, then import it and add its tag in `src/content/home/news.mdx`. Dates such as `date="2026-12-11"` are displayed as “Dec 11, 2026” at the top right of each block.

The migrated videos retain the existing default maximum width of half the viewport. Set an explicit `width` to override that limit, including `width="100%"` for the full available width.

### Put media side by side

```mdx
import MediaRow from "../../components/MediaRow.astro";
import Video from "../../components/Video.astro";

<MediaRow>

<Video src="https://www.youtube.com/embed/zd16g53LavQ" title="Trailer" width="100%" />

<Video src="https://www.youtube.com/embed/FIf5dbHN1ss" title="Demo reaction" width="100%" />

</MediaRow>
```

Video rows use two columns on wider screens and one on phones. Image rows wrap automatically.

### Add a publication or project

1. Copy an existing file in `src/content/publications/`, `src/content/projects/`, or `src/content/hobbies/`.
2. Change the component properties and Markdown paragraphs. Put new media files in `public/`.
3. Open the corresponding list in `src/content/home/`. Copy an import line with a new name and path, then insert `<YourNewName />` where it should appear.

List order is explicit in the file. There is no separate ordering database or configuration system.

### Add a homepage section

Create an MDX file in `src/content/home/` using the `Section` example. Import it into `src/pages/index.mdx`, then insert its tag where you want it. Updating navigation is optional; navigation links are defined once in `src/layouts/SiteLayout.astro`.

### Add a standalone page

Create `src/pages/my-page/index.md`:

```markdown
---
layout: ../../layouts/Subpage.astro
title: My Page
---

# My Page

Write ordinary Markdown here.
```

It will appear at `/my-page/`. For components on a standalone page, use `.mdx` and import them with paths relative to that page.

### Files and links

A file at `public/papers/example.pdf` is linked as `/papers/example.pdf`. Do not include `public` in the URL. Existing downloads keep their previous public URLs.

```mdx
import Download from "../../components/Download.astro";

<Download href="/papers/example.pdf">Download paper</Download>
```

Use `[Research continuation](#research-continued)` for links within the homepage, and `[Research](/#research)` from another page.

MDX reserves `<` and `{` for markup and expressions. Escape literal characters as `\<` and `\{` in prose. Within quoted component properties, use `&quot;` for a double quote, as demonstrated in the Crafty Piggies title.

## GitHub Pages

The workflow in `.github/workflows/deploy.yml` checks and builds pull requests. On pushes to `main`, or a manual workflow run, it also deploys the generated `dist/` directory.

In the repository's **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source before deploying this migration. The previous Jekyll branch build cannot build Astro.

Under **Settings → Pages → Custom domain**, enter `zhengluo-ai.com` and click **Save**. GitHub Actions publishing ignores `CNAME` files, so the retained `public/CNAME` does not configure the domain. The `site` value in `astro.config.mjs` configures Astro's site URL; the domain must also be saved in GitHub Pages settings. Wait for the DNS check to succeed, then enable **Enforce HTTPS** when available. See [GitHub's custom domain instructions](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

Install dependencies once on a machine with npm registry access and commit the generated `package-lock.json` with the migration. The workflow uses `npm ci` when that lockfile exists, and falls back to `npm install` while it is absent.

The initial migration environment could not reach the npm registry (`EAI_AGAIN`). Dependencies have since been installed, and the Astro checks, static build, site verification, and GitHub Actions deployment have passed.
