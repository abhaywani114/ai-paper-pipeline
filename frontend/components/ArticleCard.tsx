import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import type { ArticleSummary } from "@/lib/types";

function formatDate(value: string) {
  return new Intl.DateTimeFormat("en", { dateStyle: "medium" }).format(new Date(value));
}

export function ArticleCard({ article }: { article: ArticleSummary }) {
  return (
    <Link href={`/articles/${article.id}`} className="group block border-b border-stone-200 py-6 first:pt-0">
      <div className="flex items-start justify-between gap-6">
        <div className="min-w-0">
          <h2 className="font-serif text-xl font-semibold leading-snug text-stone-950 transition-colors group-hover:text-stone-600">
            {article.title}
          </h2>
          <p className="mt-2 line-clamp-2 text-sm leading-6 text-stone-600">{article.description}</p>
          {article.keywords.length > 0 && (
            <div className="mt-3 flex flex-wrap gap-2">
              {article.keywords.slice(0, 5).map((keyword) => (
                <span key={keyword} className="rounded-full bg-stone-100 px-2.5 py-1 text-xs text-stone-600">
                  {keyword}
                </span>
              ))}
            </div>
          )}
        </div>
        <div className="flex shrink-0 flex-col items-end gap-3">
          <ArrowUpRight className="h-4 w-4 text-stone-400 transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5" aria-hidden="true" />
          <time className="text-xs text-stone-500" dateTime={article.created_at}>{formatDate(article.created_at)}</time>
        </div>
      </div>
    </Link>
  );
}
