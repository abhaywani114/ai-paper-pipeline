import { Suspense } from "react";
import { connection } from "next/server";
import { ArticleReader } from "@/components/ArticleReader";

async function ArticleRoute({ params }: { params: Promise<{ id: string }> }) {
  await connection();
  const { id } = await params;
  const articleId = Number(id);

  if (!Number.isInteger(articleId) || articleId < 1) {
    return <p role="alert" className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">Invalid article ID.</p>;
  }

  return <ArticleReader articleId={articleId} />;
}

export default function ArticleReaderPage({ params }: { params: Promise<{ id: string }> }) {
  return (
    <main className="mx-auto w-full max-w-4xl px-5 py-10 sm:px-8 sm:py-14">
      <Suspense fallback={<p className="py-16 text-sm text-stone-500">Loading article...</p>}>
        <ArticleRoute params={params} />
      </Suspense>
    </main>
  );
}
