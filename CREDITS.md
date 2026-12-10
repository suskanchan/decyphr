# Credits

## Images
This theme ships with no third-party photography. Every image slot renders a neutral
gradient placeholder (`src/components/Media.astro`), so there is nothing to attribute.

When you add real images:
1. Put files in `public/images/` (for example `public/images/team-1.jpg`).
2. Pass the path to the component: `<Media src="/images/team-1.jpg" alt="Describe the image" ratio="4 / 5" />`.
   For articles, set `featuredImage` and `featuredImageAlt` in the Markdown frontmatter.
3. Record each image below with its source and licence (Unsplash, Pexels and similar
   licences do not require attribution, but keeping a record is good practice).

| File | Author | Source URL | Licence |
| ---- | ------ | ---------- | ------- |
|      |        |            |         |

## Fonts
Inter (variable, latin subset), SIL Open Font License 1.1, self-hosted at `public/fonts/inter-var.woff2`. Falls back to the system font stack. No external font services are used.

## Design reference
The overall layout and information architecture follow a public design reference for
visual guidance only. No code, copy or images were reused.
