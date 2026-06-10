import { motion, useInView } from "motion/react";
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import {
  ArrowLeft,
  BookOpen,
  CalendarDays,
  Clock,
  Search,
  Sparkles,
} from "lucide-react";

const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1").replace(/\/+$/, "");
const BACKEND_BASE_URL = (import.meta.env.VITE_BACKEND_URL || API_BASE_URL.replace(/\/api\/v1\/?$/, "")).replace(/\/+$/, "");

function getMediaUrl(fileUrl?: string | null) {
  if (!fileUrl) return "";
  if (fileUrl.startsWith("http://") || fileUrl.startsWith("https://")) return fileUrl;
  if (fileUrl.startsWith("/static/")) return `${BACKEND_BASE_URL}${fileUrl}`;
  if (fileUrl.startsWith("static/")) return `${BACKEND_BASE_URL}/${fileUrl}`;
  if (fileUrl.startsWith("/uploads/")) return `${BACKEND_BASE_URL}/static${fileUrl}`;
  if (fileUrl.startsWith("uploads/")) return `${BACKEND_BASE_URL}/static/${fileUrl}`;
  return fileUrl;
}

type ContentBlock = {
  type?: string;
  title?: string;
  content?: string;
  body?: string;
  src?: string;
  image?: string;
  url?: string;
  alt?: string;
};

type ApiArticle = {
  title: string;
  slug: string;
  summary: string;
  category?: string;
  tags?: string[];
  published_at?: string | null;
  created_at?: string;
  content_blocks?: ContentBlock[];
  cover_image?: { file_url?: string | null; url?: string | null; alt_text?: string | null } | null;
};

type ViewArticle = {
  title: string;
  slug: string;
  excerpt: string;
  category: string;
  date: string;
  readTime: string;
  image: string;
  heroImage: string;
  author: string;
  tags: string[];
  intro: string;
  quote: string;
  sections: { title: string; body: string; image?: string }[];
  conclusion: string;
};

const fallbackArticleImage = "https://images.unsplash.com/photo-1518779578993-ec3579fee39f?auto=format&fit=crop&w=1200&q=80";

function formatDate(value?: string | null) {
  if (!value) return "—";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return "—";
  return date.toLocaleDateString("fa-IR", { year: "numeric", month: "long", day: "numeric" });
}

function getBlockImage(block?: ContentBlock) {
  return getMediaUrl(block?.src || block?.image || block?.url || "");
}

function getArticleImage(article: ApiArticle) {
  const cover = getMediaUrl(article.cover_image?.file_url || article.cover_image?.url || "");
  if (cover) return cover;
  const imageBlock = article.content_blocks?.find((block) => block.type === "image" && getBlockImage(block));
  return getBlockImage(imageBlock) || fallbackArticleImage;
}

function mapArticle(article: ApiArticle): ViewArticle {
  const blocks = Array.isArray(article.content_blocks) ? article.content_blocks : [];
  const textBlocks = blocks.filter((block) => block.type !== "image" && (block.content || block.body));
  const imageBlocks = blocks.filter((block) => block.type === "image" && getBlockImage(block));
  const paragraphs = textBlocks.filter((block) => block.type === "paragraph" || !block.type);
  const highlights = textBlocks.filter((block) => block.type === "highlight" || block.type === "quote");
  const words = textBlocks.map((block) => block.content || block.body || "").join(" ").split(/\s+/).filter(Boolean).length;
  const readMinutes = Math.max(1, Math.ceil(words / 180));
  const sections = paragraphs.slice(1).map((block, index) => ({
    title: block.title || `بخش ${index + 1}`,
    body: block.content || block.body || "",
    image: getBlockImage(imageBlocks[index]),
  }));

  return {
    title: article.title,
    slug: article.slug,
    excerpt: article.summary,
    category: article.category || "مقاله",
    date: formatDate(article.published_at || article.created_at),
    readTime: `${readMinutes} دقیقه مطالعه`,
    image: getArticleImage(article),
    heroImage: getArticleImage(article),
    author: "یوتا",
    tags: article.tags?.length ? article.tags : [article.category || "یوتا"],
    intro: paragraphs[0]?.content || paragraphs[0]?.body || article.summary,
    quote: highlights[0]?.content || highlights[0]?.body || "هوشمندسازی زمانی ارزشمند است که داده، تجربه عملیاتی و تصمیم‌گیری انسانی را در یک مسیر واحد قرار دهد.",
    sections: sections.length ? sections : [{ title: article.category || "مقاله", body: article.summary, image: getBlockImage(imageBlocks[0]) || undefined }],
    conclusion: highlights[highlights.length - 1]?.content || highlights[highlights.length - 1]?.body || paragraphs[paragraphs.length - 1]?.content || paragraphs[paragraphs.length - 1]?.body || article.summary,
  };
}




export function Articles() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const [articles, setArticles] = useState<ViewArticle[]>([]);

  useEffect(() => {
    let isMounted = true;
    fetch(`${API_BASE_URL}/cms/articles?limit=3`)
      .then((response) => {
        if (!response.ok) throw new Error("Failed to load articles");
        return response.json();
      })
      .then((data: ApiArticle[]) => {
        if (isMounted) setArticles(Array.isArray(data) ? data.map(mapArticle).slice(0, 3) : []);
      })
      .catch((error) => {
        console.error("Articles API error:", error);
        if (isMounted) setArticles([]);
      });
    return () => { isMounted = false; };
  }, []);

  const featuredArticles = articles.slice(0, 3);

  return (
    <section
      id="articles"
      ref={ref}
      className="relative overflow-hidden bg-background px-6 py-20 text-foreground"
    >
      <div className="absolute left-0 top-16 h-72 w-72 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />
      <div className="absolute bottom-0 right-0 h-80 w-80 rounded-full bg-[var(--brand-secondary)]/10 blur-3xl" />

      <div className="relative z-10 mx-auto max-w-7xl">
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.65 }}
          className="mb-12 flex flex-col gap-5 md:flex-row md:items-end md:justify-between"
        >
          <div className="max-w-3xl">
            <div className="mb-4 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/60 px-4 py-2 text-xs font-medium text-[var(--brand-primary)] backdrop-blur-md">
              <BookOpen className="h-4 w-4" />
              مقالات و تحلیل‌ها
            </div>

            <h2 className="mb-4 text-2xl font-semibold leading-tight md:text-4xl">
              بینش‌های تخصصی درباره هوش مصنوعی صنعتی
            </h2>

            <p className="max-w-2xl text-sm leading-7 text-muted-foreground md:text-base">
              تازه‌ترین مقاله‌ها و تجربه‌های کاربردی یوتا درباره داده، مدل‌سازی، پایش هوشمند و تصمیم‌سازی صنعتی.
            </p>
          </div>

          <Link
            to="/articles"
            className="group inline-flex w-fit items-center gap-3 rounded-xl border border-[var(--brand-primary-border)] bg-card/70 px-5 py-3 text-sm font-medium text-[var(--brand-primary)] backdrop-blur-md transition-all duration-300 hover:border-[var(--brand-primary)] hover:bg-[var(--brand-primary)] hover:text-background"
          >
            مشاهده همه مقالات
            <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
          </Link>
        </motion.div>

        <div className="grid gap-6 md:grid-cols-3">
          {featuredArticles.map((article, index) => (
            <motion.article
              key={article.slug}
              initial={{ opacity: 0, y: 32 }}
              animate={isInView ? { opacity: 1, y: 0 } : {}}
              transition={{ duration: 0.7, delay: 0.08 + index * 0.1 }}
              className="group overflow-hidden rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 backdrop-blur-xl transition-all duration-500 hover:-translate-y-2 hover:border-[var(--brand-primary)]"
            >
              <Link to={`/articles/${article.slug}`} className="block">
                <div className="relative h-56 overflow-hidden">
                  <img
                    src={article.image}
                    alt={article.title}
                    className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-110"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-background/90 via-background/20 to-transparent" />
                  <span className="absolute bottom-4 right-4 rounded-full bg-[var(--brand-primary)] px-3 py-1.5 text-xs font-medium text-background">
                    {article.category}
                  </span>
                </div>

                <div className="p-6">
                  <div className="mb-4 flex flex-wrap gap-3 text-xs text-muted-foreground">
                    <span className="inline-flex items-center gap-1">
                      <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                      {article.date}
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <Clock className="h-4 w-4 text-[var(--brand-primary)]" />
                      {article.readTime}
                    </span>
                  </div>

                  <h3 className="mb-3 text-lg font-semibold leading-8 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                    {article.title}
                  </h3>

                  <p className="mb-5 line-clamp-3 text-sm leading-7 text-muted-foreground">
                    {article.excerpt}
                  </p>

                  <span className="inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                    خواندن مقاله
                    <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
                  </span>
                </div>
              </Link>
            </motion.article>
          ))}
        </div>
      </div>
    </section>
  );
}
