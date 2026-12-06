import { Suspense } from "react";
import { connection } from "next/server";
import { JobStatus } from "@/components/JobStatus";

async function JobRoute({ params }: { params: Promise<{ id: string }> }) {
  await connection();
  const { id } = await params;
  const jobId = Number(id);

  if (!Number.isInteger(jobId) || jobId < 1) {
    return (
      <p role="alert" className="rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
        Invalid generation job ID.
      </p>
    );
  }

  return <JobStatus jobId={jobId} />;
}

export default function JobPage({ params }: { params: Promise<{ id: string }> }) {
  return (
    <main className="mx-auto w-full max-w-2xl px-5 py-14 sm:px-8 sm:py-20">
      <Suspense fallback={<div className="rounded-lg border border-stone-200 p-12 text-center text-sm text-stone-500">Loading job status...</div>}>
        <JobRoute params={params} />
      </Suspense>
    </main>
  );
}
