import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/seo";

// Re-rendered on the server (not fixed at build) so SITE_URL matches the site it is served from.
export const revalidate = 3600;

const PRIVATE = ["/admin", "/dashboard", "/partner", "/login", "/register", "/api/", "/hospitals/compare", "/packages/compare"];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: "*", allow: "/", disallow: [...PRIVATE, ...["ru", "en"].flatMap((l) => PRIVATE.map((p) => `/${l}${p}`))] }],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
