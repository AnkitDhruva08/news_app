// Types
// utils/types.ts
export interface NewsArticle {
    id?: number;
    title: string;
    description?: string;
    content: string;
    url: string;
    imageUrl?: string;      // frontend alias for url_to_image
    publishedAt: string;
    sourceName?: string;
    author: string;
    category?: string;      // not in DB yet, but safe for UI filtering
  }
  