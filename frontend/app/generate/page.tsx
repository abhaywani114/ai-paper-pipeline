import { PdfUploader } from "@/components/PdfUploader";

export default function GeneratePage() {
  return (
    <main className="mx-auto w-full max-w-3xl px-5 py-10 sm:px-8 sm:py-14">
      <div className="mb-8">
        <p className="text-sm font-medium text-stone-500">New article</p>
        <h1 className="mt-2 font-serif text-3xl font-semibold text-stone-950 sm:text-4xl">Upload a research paper</h1>
        <p className="mt-3 max-w-xl text-sm leading-6 text-stone-600">
          Upload a PDF to begin generating a readable, technically detailed article.
        </p>
      </div>
      <PdfUploader />
    </main>
  );
}
