import type { Metadata } from "next";
import { Source_Serif_4, Inter } from "next/font/google";
import "katex/dist/katex.min.css";
import "highlight.js/styles/github.css";
import "./globals.css";
import { Navbar } from "@/components/Navbar";

const sans = Inter({ variable: "--font-sans", subsets: ["latin"] });
const serif = Source_Serif_4({ variable: "--font-serif", subsets: ["latin"] });

export const metadata: Metadata = {
  title: "PaperPipeline",
  description: "Turn research papers into readable technical articles.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className={`${sans.variable} ${serif.variable}`}>
      <body className="min-h-screen bg-[#fbfaf7] text-stone-950 antialiased">
        <Navbar />
        {children}
      </body>
    </html>
  );
}
