"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { AlertCircle, CheckCircle2, LoaderCircle, Clock3 } from "lucide-react";
import { getJob } from "@/lib/api";
import type { GenerationJobStatus } from "@/lib/types";

export function JobStatus({ jobId }: { jobId: number }) {
  const router = useRouter();
  const [job, setJob] = useState<GenerationJobStatus | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let stopped = false;

    async function poll() {
      try {
        const current = await getJob(jobId);
        if (stopped) return;
        setJob(current);
        setError(null);

        if (current.status === "completed" && current.article_id) {
          router.replace(`/articles/${current.article_id}`);
        } else if (current.status === "pending" || current.status === "processing") {
          window.setTimeout(poll, 3000);
        }
      } catch (cause) {
        if (stopped) return;
        setError(cause instanceof Error ? cause.message : "Could not load job status.");
        window.setTimeout(poll, 5000);
      }
    }

    void poll();
    return () => { stopped = true; };
  }, [jobId, router]);

  const status = job?.status;
  const busy = status === "pending" || status === "processing";

  return (
    <div className="rounded-lg border border-stone-200 bg-white p-8 text-center sm:p-12">
      {busy ? (
        <>
          <LoaderCircle className="mx-auto h-9 w-9 animate-spin text-stone-700" aria-hidden="true" />
          <h1 className="mt-5 font-serif text-2xl font-semibold text-stone-950">
            {status === "pending" ? "Generation queued" : "Generating article"}
          </h1>
          <p className="mt-2 text-sm text-stone-600">Please keep this page open while your PDF is processed.</p>
        </>
      ) : status === "completed" ? (
        <>
          <CheckCircle2 className="mx-auto h-9 w-9 text-emerald-700" aria-hidden="true" />
          <h1 className="mt-5 font-serif text-2xl font-semibold text-stone-950">Article ready</h1>
          <p className="mt-2 text-sm text-stone-600">Opening the generated article.</p>
        </>
      ) : status === "failed" ? (
        <>
          <AlertCircle className="mx-auto h-9 w-9 text-red-700" aria-hidden="true" />
          <h1 className="mt-5 font-serif text-2xl font-semibold text-stone-950">Generation failed</h1>
          <p className="mt-3 text-sm text-red-700">{job?.error_message || "The pipeline could not generate this article."}</p>
        </>
      ) : error ? (
        <>
          <AlertCircle className="mx-auto h-9 w-9 text-red-700" aria-hidden="true" />
          <h1 className="mt-5 font-serif text-2xl font-semibold text-stone-950">Unable to load status</h1>
          <p role="alert" className="mt-3 text-sm text-red-700">{error}</p>
        </>
      ) : (
        <>
          <Clock3 className="mx-auto h-9 w-9 text-stone-500" aria-hidden="true" />
          <h1 className="mt-5 font-serif text-2xl font-semibold text-stone-950">Checking job status</h1>
        </>
      )}
    </div>
  );
}
