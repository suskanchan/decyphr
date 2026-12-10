import { getCollection, type CollectionEntry } from "astro:content";

export type Post = CollectionEntry<"insights">;

export const slugify = (s: string) =>
  s.toLowerCase().trim().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");

export async function getPosts(): Promise<Post[]> {
  const posts = await getCollection("insights", ({ data }) => !data.draft);
  return posts.sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());
}

export const readingTime = (body = "") => Math.max(1, Math.ceil(body.trim().split(/\s+/).length / 220));
export const formatDate = (d: Date) => d.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });
export const unique = (items: string[]) => [...new Set(items)];
