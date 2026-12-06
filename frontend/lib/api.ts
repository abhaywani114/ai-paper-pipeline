import type { ArticleDetail, ArticleSummary, GenerationJobStatus, JobCreated } from "./types";

const API_URL = (process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000").replace(/\/$/, "");

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, init);

  if (!response.ok) {
    let message = `Request failed (${response.status})`;
    try {
      const body = await response.json();
      if (typeof body.detail === "string") message = body.detail;
    } catch {
      // Keep the fallback status message.
    }
    throw new Error(message);
  }

  return response.json() as Promise<T>;
}

export function generateArticle(file: File): Promise<JobCreated> {
  const formData = new FormData();
  formData.append("file", file);
  return request<JobCreated>("/api/articles/generate", {
    method: "POST",
    body: formData,
  });
}

export function listArticles(): Promise<ArticleSummary[]> {
  return request<ArticleSummary[]>("/api/articles", { cache: "no-store" });
}

export function getArticle(id: number): Promise<ArticleDetail> {
  return request<ArticleDetail>(`/api/articles/${id}`, { cache: "no-store" });
}

export function getJob(id: number): Promise<GenerationJobStatus> {
  return request<GenerationJobStatus>(`/api/jobs/${id}`, { cache: "no-store" });
}
