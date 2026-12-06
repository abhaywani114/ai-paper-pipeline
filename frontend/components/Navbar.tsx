import Link from "next/link";
import { FileText, Library, Upload } from "lucide-react";

export function Navbar() {
  return (
    <header className="border-b border-stone-200 bg-white">
      <nav className="mx-auto flex h-16 max-w-6xl items-center justify-between px-5 sm:px-8" aria-label="Primary navigation">
        <Link href="/" className="flex items-center gap-2 font-serif text-lg font-semibold text-stone-950">
          <FileText className="h-5 w-5" aria-hidden="true" />
          PaperPipeline
        </Link>
        <div className="flex items-center gap-1 sm:gap-2">
          <Link href="/articles" className="flex items-center gap-2 rounded-md px-3 py-2 text-sm font-medium text-stone-600 hover:bg-stone-100 hover:text-stone-950">
            <Library className="h-4 w-4" aria-hidden="true" />
            <span className="hidden sm:inline">Library</span>
          </Link>
          <Link href="/generate" className="flex items-center gap-2 rounded-md bg-stone-950 px-3 py-2 text-sm font-medium text-white hover:bg-stone-800">
            <Upload className="h-4 w-4" aria-hidden="true" />
            <span>Generate</span>
          </Link>
        </div>
      </nav>
    </header>
  );
}
