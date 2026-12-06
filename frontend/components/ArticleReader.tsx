"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowLeft, Download } from "lucide-react";
import { ArticleRenderer } from "@/components/ArticleRenderer";
import { getArticle } from "@/lib/api";
import type { ArticleDetail } from "@/lib/types";

export function ArticleReader({ articleId }: { articleId: number }) {
  const [article, setArticle] = useState<ArticleDetail | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getArticle(articleId)
      .then(setArticle)
      .catch((cause) => setError(cause instanceof Error ? cause.message : "Could not load the article."))
      .finally(() => setLoading(false));
  }, [articleId]);

  if (loading) return <p className="py-16 text-sm text-stone-500">Loading article...</p>;
  if (error) return <p role="alert" className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>;
  if (!article) return null;

  const createdAt = new Intl.DateTimeFormat("en", { dateStyle: "long" }).format(new Date(article.created_at));

  function downloadMarkdown() {
    if (!article) return;
    const filename = article.title
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-|-$/g, "") || `article-${article.id}`;
    const blob = new Blob([article.markdown], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = `${filename}.md`;
    document.body.appendChild(anchor);
    anchor.click();
    anchor.remove();
    URL.revokeObjectURL(url);
  }

  return (
    <>
      <div className="flex items-center justify-between">
        <Link href="/articles" className="mb-8 inline-flex items-center gap-2 text-sm font-medium text-stone-600 hover:text-stone-950">
          <ArrowLeft className="h-4 w-4" aria-hidden="true" /> Article library
        </Link>
        <button onClick={downloadMarkdown} className="mb-8 inline-flex items-center justify-center gap-2 rounded-md border border-stone-300 bg-white px-4 py-2 text-sm font-medium text-stone-700 shadow-sm hover:bg-stone-100">
          <Download className="h-4 w-4" aria-hidden="true" /> Download Markdown
        </button>
      </div>
      <header className="border-b border-stone-200 pb-8">
        <h1 className="font-serif text-4xl font-semibold leading-tight text-stone-950 sm:text-5xl">{article.title}</h1>
        <p className="mt-5 max-w-2xl text-lg leading-8 text-stone-600">{article.description}</p>
        {article.keywords.length > 0 && (
          <div className="mt-5 flex flex-wrap gap-2">
            {article.keywords.map((keyword) => (
              <span key={keyword} className="rounded-full border border-stone-200 px-3 py-1 text-xs text-stone-600">{keyword}</span>
            ))}
          </div>
        )}
        <p className="mt-5 text-xs text-stone-500">{createdAt} · Source: {article.original_filename}</p>
      </header>
      <div className="py-10"><ArticleRenderer markdown={article.markdown} /></div>
    </>
  );
}
