"use client";

import { useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { FileText, LoaderCircle, Upload } from "lucide-react";
import { generateArticle } from "@/lib/api";

const MAX_PDF_SIZE = 50 * 1024 * 1024;

export function PdfUploader() {
  const router = useRouter();
  const inputRef = useRef<HTMLInputElement>(null);
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [uploading, setUploading] = useState(false);

  function selectFile(selected: File | undefined) {
    setError(null);
    if (!selected) return;
    if (!selected.name.toLowerCase().endsWith(".pdf")) {
      setError("Please select a PDF file.");
      return;
    }
    if (selected.size > MAX_PDF_SIZE) {
      setError("PDF files must be 50 MB or smaller.");
      return;
    }
    setFile(selected);
  }

  async function submit() {
    if (!file) {
      setError("Select a PDF before starting.");
      return;
    }
    setUploading(true);
    setError(null);
    try {
      const job = await generateArticle(file);
      router.push(`/jobs/${job.id}`);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Could not start article generation.");
      setUploading(false);
    }
  }

  return (
    <div>
      <div
        role="button"
        tabIndex={0}
        onClick={() => inputRef.current?.click()}
        onKeyDown={(event) => {
          if (event.key === "Enter" || event.key === " ") inputRef.current?.click();
        }}
        onDragOver={(event) => event.preventDefault()}
        onDrop={(event) => {
          event.preventDefault();
          selectFile(event.dataTransfer.files[0]);
        }}
        className="flex min-h-72 cursor-pointer flex-col items-center justify-center rounded-lg border border-dashed border-stone-300 bg-stone-50 px-6 text-center hover:border-stone-400 hover:bg-stone-100"
      >
        <input
          ref={inputRef}
          type="file"
          accept="application/pdf,.pdf"
          className="sr-only"
          onChange={(event) => selectFile(event.target.files?.[0])}
        />
        {file ? (
          <>
            <FileText className="h-8 w-8 text-stone-700" aria-hidden="true" />
            <p className="mt-4 max-w-md break-all font-medium text-stone-950">{file.name}</p>
            <p className="mt-1 text-sm text-stone-500">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
            <span className="mt-5 rounded-md border border-stone-300 bg-white px-3 py-2 text-sm font-medium text-stone-700">Choose another PDF</span>
          </>
        ) : (
          <>
            <Upload className="h-8 w-8 text-stone-700" aria-hidden="true" />
            <p className="mt-4 font-medium text-stone-950">Drop a research PDF here</p>
            <p className="mt-1 text-sm text-stone-500">or choose a file from your computer</p>
            <span className="mt-5 rounded-md bg-stone-950 px-4 py-2 text-sm font-medium text-white">Browse files</span>
          </>
        )}
      </div>

      {error && <p role="alert" className="mt-4 rounded-md border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>}

      <button
        type="button"
        onClick={submit}
        disabled={!file || uploading}
        className="mt-5 flex w-full items-center justify-center gap-2 rounded-md bg-stone-950 px-4 py-3 text-sm font-medium text-white disabled:cursor-not-allowed disabled:opacity-40"
      >
        {uploading && <LoaderCircle className="h-4 w-4 animate-spin" aria-hidden="true" />}
        {uploading ? "Starting generation" : "Generate article"}
      </button>
    </div>
  );
}
