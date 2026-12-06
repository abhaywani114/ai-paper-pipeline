"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Upload } from "lucide-react";
import { ArticleCard } from "@/components/ArticleCard";
import { listArticles } from "@/lib/api";
import type { ArticleSummary } from "@/lib/types";

export default function Home() {
  const [articles, setArticles] = useState<ArticleSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listArticles()
      .then(setArticles)
      .catch((cause) => setError(cause instanceof Error ? cause.message : "Could not load recent articles."))
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="mx-auto w-full max-w-6xl px-5 py-12 sm:px-8 sm:py-16">
      <section className="grid items-end gap-8 border-b border-stone-200 pb-10 md:grid-cols-[1fr_auto]">
        <div>
          <p className="text-sm font-medium text-stone-500">PaperPipeline</p>
          <h1 className="mt-3 max-w-2xl font-serif text-4xl font-semibold leading-tight text-stone-950 sm:text-5xl">
            Turn research papers into readable technical articles.
          </h1>
        </div>
        <Link href="/generate" className="flex w-full items-center justify-center gap-2 rounded-md bg-stone-950 px-5 py-3 text-sm font-medium text-white md:w-auto">
          <Upload className="h-4 w-4" aria-hidden="true" />
          Generate article
        </Link>
      </section>

      <section className="pt-10">
        <div className="mb-2 flex items-center justify-between">
          <h2 className="font-serif text-2xl font-semibold text-stone-950">Recent articles</h2>
          {articles.length > 0 && <Link href="/articles" className="text-sm font-medium text-stone-600 hover:text-stone-950">View library</Link>}
        </div>

        {loading ? (
          <p className="border-b border-stone-200 py-10 text-sm text-stone-500">Loading articles...</p>
        ) : error ? (
          <p role="alert" className="mt-4 rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>
        ) : articles.length === 0 ? (
          <div className="mt-4 rounded-lg border border-stone-200 px-6 py-14 text-center">
            <h3 className="font-serif text-xl font-semibold text-stone-950">No articles generated yet</h3>
            <p className="mt-2 text-sm text-stone-600">Upload your first research paper to get started.</p>
            <Link href="/generate" className="mt-5 inline-block rounded-md border border-stone-300 px-4 py-2 text-sm font-medium text-stone-800">Upload PDF</Link>
          </div>
        ) : (
          <div className="mt-4">{articles.slice(0, 6).map((article) => <ArticleCard key={article.id} article={article} />)}</div>
        )}
      </section>
    </main>
  );
}
