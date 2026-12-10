# Stravelle: Astro theme

A consulting-site theme built with Astro. Plain Astro components, CSS variables, no CSS framework, almost no JavaScript (only the mobile menu).

## Commands
- `npm run dev -- --port 4322`: local dev server
- `npm run build`: production build into `dist/`
- `npm run preview`: serve the built site
- If the dev server shows stale or missing content: `rm -rf .astro node_modules/.astro` and restart.

## Where things live
- Pages: `src/pages/`. Each file is a route.
- Shared layout (head, SEO, header, footer): `src/layouts/BaseLayout.astro`
- Components: `src/components/`
- Site name, nav links, contact details, social links: `src/data/site.ts`
- Colours, type scale, spacing: `src/styles/tokens.css`
- Base and global styles: `src/styles/global.css`
- Images: `public/images/` (record each one in `CREDITS.md`)
- Fonts: system font stack (no font files)

## Edit an existing page
Open its file in `src/pages/` (for example `about.astro`) and change the copy or sections directly. Navigation and footer links come from `src/data/site.ts`.

## Add a new page
1. Create `src/pages/my-page.astro`, which becomes `/my-page`.
2. Wrap content in the layout:
   ```astro
   ---
   import BaseLayout from "../layouts/BaseLayout.astro";
   ---
   <BaseLayout title="My Page" description="Short description for search engines.">
     <section class="section"><div class="container"><h1>My Page</h1></div></section>
   </BaseLayout>
   ```
3. To show it in the menu or footer, add it to `src/data/site.ts`.

## Publish a Markdown article
Create a `.md` file in `src/content/insights/`. The filename becomes the URL (`my-post.md` is `/insights/my-post`). Frontmatter:

```yaml
---
title: "Article title"
description: "One or two sentences for the listing and search results."
pubDate: 2026-12-01
category: "Strategy"
tags: ["focus", "planning"]
featuredImage: "/images/my-post.jpg"   # optional
featuredImageAlt: "Describe the image"  # optional
featured: false                          # true pins it as the featured post
draft: false                             # true hides it everywhere
sample: false                            # true shows a "Sample" badge
---
Your article in Markdown.
```
New categories and tags get their own archive pages automatically.

## Images
Put files in `public/images/` and pass the path: `<Media src="/images/team-1.jpg" alt="Describe it" ratio="4 / 5" />`. Without `src`, a neutral placeholder is shown.

## Forms
The contact form and the footer newsletter form post to [Web3Forms](https://web3forms.com). Get a free access key there and set it in `src/data/site.ts` (`form.accessKey`). Set `form.thanksUrl` to your live domain's `/thanks` page. Submissions are emailed to the address you registered the key with. Until you replace `YOUR_ACCESS_KEY`, submissions are rejected.
