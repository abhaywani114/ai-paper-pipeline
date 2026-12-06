export type ArticleSummary = {
  id: number;
  title: string;
  description: string;
  keywords: string[];
  created_at: string;
};

export type ArticleDetail = ArticleSummary & {
  markdown: string;
  original_filename: string;
};

export type GenerationJobStatus = {
  id: number;
  status: "pending" | "processing" | "completed" | "failed";
  error_message: string | null;
  article_id: number | null;
  created_at: string;
  completed_at: string | null;
};

export type JobCreated = {
  id: number;
  status: string;
};
