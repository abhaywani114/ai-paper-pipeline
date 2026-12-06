"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Plus } from "lucide-react";
import { ArticleCard } from "@/components/ArticleCard";
import { listArticles } from "@/lib/api";
import type { ArticleSummary } from "@/lib/types";

export default function ArticlesPage() {
  const [articles, setArticles] = useState<ArticleSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listArticles()
      .then(setArticles)
      .catch((cause) => setError(cause instanceof Error ? cause.message : "Could not load articles."))
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="mx-auto w-full max-w-5xl px-5 py-10 sm:px-8 sm:py-14">
      <div className="mb-9 flex items-end justify-between gap-4">
        <div>
          <p className="text-sm font-medium text-stone-500">Collection</p>
          <h1 className="mt-2 font-serif text-3xl font-semibold text-stone-950 sm:text-4xl">Article library</h1>
        </div>
        <Link href="/generate" className="flex shrink-0 items-center gap-2 rounded-md bg-stone-950 px-3 py-2 text-sm font-medium text-white">
          <Plus className="h-4 w-4" aria-hidden="true" />
          <span className="hidden sm:inline">New article</span>
        </Link>
      </div>

      {loading ? (
        <p className="border-y border-stone-200 py-10 text-sm text-stone-500">Loading articles...</p>
      ) : error ? (
        <p role="alert" className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>
      ) : articles.length === 0 ? (
        <div className="rounded-lg border border-stone-200 px-6 py-16 text-center">
          <h2 className="font-serif text-xl font-semibold text-stone-950">No articles yet</h2>
          <p className="mt-2 text-sm text-stone-600">Upload a research paper to create the first article.</p>
          <Link href="/generate" className="mt-5 inline-block rounded-md bg-stone-950 px-4 py-2 text-sm font-medium text-white">Generate an article</Link>
        </div>
      ) : (
        <div>{articles.map((article) => <ArticleCard key={article.id} article={article} />)}</div>
      )}
    </main>
  );
}
