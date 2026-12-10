# Adding an Insights article

1. Create a new file in `src/content/insights/`, e.g. `my-new-article.md`. The filename becomes the URL: `/insights/my-new-article`.
2. Start it with this frontmatter, then write the article in Markdown below it:

```md
---
title: "Your article title"
description: "One or two sentences shown on cards and in search results."
pubDate: 2026-12-10
category: "Strategy"          # one category; also creates /insights/category/strategy
tags: ["tag-one", "tag-two"]  # optional; each creates /insights/tag/tag-one
featuredImage: "/images/insights/my-image.jpg"   # optional, file lives in public/images/insights/
featuredImageAlt: "Describe the image"
featured: false               # true shows it as the featured article (newest featured wins)
draft: false                  # true hides it from the site
---
Your article starts here...
```

3. Save. The listing, article page, category and tag pages update automatically. No page or component needs editing.
