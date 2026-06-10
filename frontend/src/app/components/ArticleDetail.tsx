import { motion } from "motion/react";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";
import {
  ArrowLeft,
  ArrowRight,
  CalendarDays,
  CheckCircle2,
  Clock,
  PenLine,
  Quote,
  Share2,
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


export function ArticleDetail() {
  const { slug } = useParams();
  const [article, setArticle] = useState<ViewArticle | null>(null);
  const [relatedArticles, setRelatedArticles] = useState<ViewArticle[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    let isMounted = true;
    setIsLoading(true);

    Promise.all([
      fetch(`${API_BASE_URL}/cms/articles/${slug}`).then((response) => {
        if (!response.ok) throw new Error("Failed to load article");
        return response.json();
      }),
      fetch(`${API_BASE_URL}/cms/articles?limit=12`).then((response) => {
        if (!response.ok) throw new Error("Failed to load related articles");
        return response.json();
      }),
    ])
      .then(([articleData, articlesData]: [ApiArticle, ApiArticle[]]) => {
        if (!isMounted) return;
        const mappedArticle = mapArticle(articleData);
        setArticle(mappedArticle);
        setRelatedArticles(
          Array.isArray(articlesData)
            ? articlesData.map(mapArticle).filter((item) => item.slug !== mappedArticle.slug).slice(0, 3)
            : []
        );
      })
      .catch((error) => {
        console.error("Article detail API error:", error);
        if (isMounted) {
          setArticle(null);
          setRelatedArticles([]);
        }
      })
      .finally(() => {
        if (isMounted) setIsLoading(false);
      });

    return () => { isMounted = false; };
  }, [slug]);

  if (isLoading) {
    return (
      <main className="min-h-screen bg-background px-6 pt-36 text-foreground">
        <div className="mx-auto max-w-3xl rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-10 text-center backdrop-blur-xl">
          <h1 className="text-2xl font-semibold">در حال بارگذاری مقاله...</h1>
        </div>
      </main>
    );
  }

  if (!article) {
    return (
      <main className="min-h-screen bg-background px-6 pt-36 text-foreground">
        <div className="mx-auto max-w-3xl rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-10 text-center backdrop-blur-xl">
          <h1 className="mb-4 text-2xl font-semibold">مقاله پیدا نشد</h1>
          <p className="mb-8 text-sm leading-7 text-muted-foreground">
            مقاله‌ای با این آدرس وجود ندارد. می‌توانید به صفحه مقالات برگردید.
          </p>
          <Link
            to="/articles"
            className="inline-flex items-center gap-2 rounded-xl bg-[var(--brand-primary)] px-6 py-3 text-sm font-medium text-background"
          >
            <ArrowRight className="h-4 w-4" />
            بازگشت به مقالات
          </Link>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-background pt-24 text-foreground">
      <section className="relative overflow-hidden px-6 py-10 md:py-14">
        <div className="absolute left-0 top-0 h-96 w-96 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />
        <div className="absolute bottom-0 right-0 h-96 w-96 rounded-full bg-[var(--brand-secondary)]/10 blur-3xl" />

        <div className="relative z-10 mx-auto max-w-7xl">
          <Link
            to="/articles"
            className="mb-8 inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)] transition-all duration-300 hover:gap-3"
          >
            <ArrowRight className="h-4 w-4" />
            بازگشت به همه مقالات
          </Link>

          <div className="grid gap-10 lg:grid-cols-[1.1fr_0.9fr] lg:items-center">
            <motion.div
              initial={{ opacity: 0, x: 30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.7 }}
            >
              <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/70 px-4 py-2 text-xs text-[var(--brand-primary)] backdrop-blur-md">
                <PenLine className="h-4 w-4" />
                {article.category}
              </div>

              <h1 className="mb-6 text-3xl font-semibold leading-tight md:text-5xl">
                {article.title}
              </h1>

              <p className="mb-8 text-base leading-9 text-muted-foreground md:text-lg">
                {article.excerpt}
              </p>

              <div className="flex flex-wrap gap-4 text-sm text-muted-foreground">
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <PenLine className="h-4 w-4 text-[var(--brand-primary)]" />
                  {article.author}
                </span>
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                  {article.date}
                </span>
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <Clock className="h-4 w-4 text-[var(--brand-primary)]" />
                  {article.readTime}
                </span>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, x: -30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.7, delay: 0.1 }}
              className="relative"
            >
              <div className="absolute -inset-4 rounded-[2rem] bg-gradient-to-l from-[var(--brand-primary)]/20 to-[var(--brand-secondary)]/20 blur-2xl" />
              <div className="relative overflow-hidden rounded-[2rem] border border-[var(--brand-primary-border)] bg-card">
                <img
                  src={article.heroImage}
                  alt={article.title}
                  className="h-[380px] w-full object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-background/80 to-transparent" />
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      <section className="px-6 pb-20">
        <div className="mx-auto grid max-w-7xl gap-10 lg:grid-cols-[280px_1fr]">
          <aside className="hidden lg:block">
            <div className="sticky top-28 rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl">
              <h2 className="mb-5 text-base font-semibold">اطلاعات مقاله</h2>

              <div className="space-y-4 text-sm text-muted-foreground">
                <div>
                  <span className="mb-1 block text-foreground">دسته‌بندی</span>
                  {article.category}
                </div>
                <div>
                  <span className="mb-1 block text-foreground">نویسنده</span>
                  {article.author}
                </div>
                <div>
                  <span className="mb-1 block text-foreground">زمان مطالعه</span>
                  {article.readTime}
                </div>
              </div>

              <div className="my-6 h-px bg-[var(--brand-primary-border)]" />

              <div className="mb-6 flex flex-wrap gap-2">
                {article.tags.map((tag) => (
                  <span
                    key={tag}
                    className="rounded-full border border-[var(--brand-primary-border)] px-3 py-1 text-xs text-muted-foreground"
                  >
                    {tag}
                  </span>
                ))}
              </div>

              <button className="flex w-full items-center justify-center gap-2 rounded-xl border border-[var(--brand-primary-border)] px-4 py-3 text-sm font-medium text-[var(--brand-primary)] transition-colors duration-300 hover:bg-[var(--brand-primary)] hover:text-background">
                <Share2 className="h-4 w-4" />
                اشتراک‌گذاری
              </button>
            </div>
          </aside>

          <article className="overflow-hidden rounded-[2rem] border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl md:p-10">
            <p className="mb-10 text-base leading-9 text-muted-foreground md:text-lg">
              {article.intro}
            </p>

            <div className="mb-10 rounded-3xl border border-[var(--brand-primary-border)] bg-background/50 p-6 md:p-8">
              <Quote className="mb-5 h-8 w-8 text-[var(--brand-primary)]" />
              <p className="text-lg font-medium leading-10 text-foreground">
                {article.quote}
              </p>
            </div>

            <div className="space-y-12">
              {article.sections.map((section, index) => (
                <section key={section.title}>
                  <div className="mb-5 flex items-center gap-3">
                    <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-[var(--brand-primary)] text-sm font-semibold text-background">
                      {index + 1}
                    </span>
                    <h2 className="text-xl font-semibold">{section.title}</h2>
                  </div>

                  <p className="text-base leading-9 text-muted-foreground">
                    {section.body}
                  </p>

                  {section.image && (
                    <div className="mt-7 overflow-hidden rounded-3xl border border-[var(--brand-primary-border)]">
                      <img
                        src={section.image}
                        alt={section.title}
                        className="h-[320px] w-full object-cover"
                      />
                    </div>
                  )}
                </section>
              ))}
            </div>

            <div className="mt-12 rounded-3xl border border-[var(--brand-primary-border)] bg-gradient-to-l from-[var(--brand-primary)]/15 to-[var(--brand-secondary)]/15 p-8">
              <div className="mb-4 flex items-center gap-3">
                <CheckCircle2 className="h-6 w-6 text-[var(--brand-primary)]" />
                <h2 className="text-xl font-semibold">جمع‌بندی</h2>
              </div>
              <p className="text-base leading-9 text-muted-foreground">
                {article.conclusion}
              </p>
            </div>
          </article>
        </div>
      </section>

      <section className="border-t border-[var(--brand-primary-border)] px-6 py-16">
        <div className="mx-auto max-w-7xl">
          <div className="mb-10 flex items-center justify-between gap-6">
            <div>
              <h2 className="mb-3 text-2xl font-semibold">مقالات مرتبط</h2>
              <p className="text-sm text-muted-foreground">
                پیشنهادهایی برای ادامه مطالعه در حوزه هوش مصنوعی صنعتی
              </p>
            </div>

            <Link
              to="/articles"
              className="hidden items-center gap-2 text-sm font-medium text-[var(--brand-primary)] md:inline-flex"
            >
              همه مقالات
              <ArrowLeft className="h-4 w-4" />
            </Link>
          </div>

          <div className="grid gap-6 md:grid-cols-3">
            {relatedArticles.map((item) => (
              <Link
                key={item.slug}
                to={`/articles/${item.slug}`}
                className="group rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl transition-all duration-300 hover:-translate-y-2 hover:border-[var(--brand-primary)]"
              >
                <span className="mb-4 inline-block rounded-full bg-[var(--brand-primary)]/10 px-3 py-1 text-xs text-[var(--brand-primary)]">
                  {item.category}
                </span>

                <h3 className="mb-3 text-lg font-semibold leading-8 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                  {item.title}
                </h3>

                <p className="mb-5 text-sm leading-7 text-muted-foreground">
                  {item.excerpt}
                </p>

                <span className="inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                  خواندن مقاله
                  <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
                </span>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
