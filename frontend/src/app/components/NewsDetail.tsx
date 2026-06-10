import { motion } from "motion/react";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";
import {
  ArrowLeft,
  ArrowRight,
  CalendarDays,
  CheckCircle2,
  Clock3,
  MapPin,
  Megaphone,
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

type ContentBlock = { type?: string; title?: string; content?: string; body?: string; src?: string; image?: string; url?: string; alt?: string };
type ApiNews = { title: string; slug: string; summary: string; is_breaking_news?: boolean; published_at?: string | null; created_at?: string; content_blocks?: ContentBlock[]; cover_image?: { file_url?: string | null; url?: string | null; alt_text?: string | null } | null };
type ViewNews = { title: string; slug: string; summary: string; category: string; date: string; time: string; image: string; heroImage: string; source: string; location: string; readTime: string; tags: string[]; highlights: string[]; lead: string; quote?: string; paragraphs: { title?: string; body: string; image?: string }[] };
const fallbackNewsImage = "https://images.unsplash.com/photo-1495020689067-958852a7765e?auto=format&fit=crop&w=1200&q=80";
function formatDate(value?: string | null) { if (!value) return "—"; const date = new Date(value); if (Number.isNaN(date.getTime())) return "—"; return date.toLocaleDateString("fa-IR", { year: "numeric", month: "long", day: "numeric" }); }
function formatTime(value?: string | null) { if (!value) return "—"; const date = new Date(value); if (Number.isNaN(date.getTime())) return "—"; return date.toLocaleTimeString("fa-IR", { hour: "2-digit", minute: "2-digit" }); }
function getBlockImage(block?: ContentBlock) { return getMediaUrl(block?.src || block?.image || block?.url || ""); }
function getNewsImage(news: ApiNews) { const cover = getMediaUrl(news.cover_image?.file_url || news.cover_image?.url || ""); if (cover) return cover; const imageBlock = news.content_blocks?.find((block) => block.type === "image" && getBlockImage(block)); return getBlockImage(imageBlock) || fallbackNewsImage; }
function mapNews(news: ApiNews): ViewNews { const blocks = Array.isArray(news.content_blocks) ? news.content_blocks : []; const textBlocks = blocks.filter((block) => block.type !== "image" && (block.content || block.body)); const imageBlocks = blocks.filter((block) => block.type === "image" && getBlockImage(block)); const paragraphs = textBlocks.filter((block) => block.type === "paragraph" || !block.type); const highlights = textBlocks.filter((block) => block.type === "highlight").map((block) => block.content || block.body || "").filter(Boolean); const quoteBlock = textBlocks.find((block) => block.type === "quote"); const words = textBlocks.map((block) => block.content || block.body || "").join(" ").split(/\s+/).filter(Boolean).length; const readMinutes = Math.max(1, Math.ceil(words / 180)); const dateValue = news.published_at || news.created_at; const mappedParagraphs = paragraphs.map((block, index) => ({ title: block.title, body: block.content || block.body || "", image: getBlockImage(imageBlocks[index]) || undefined })); return { title: news.title, slug: news.slug, summary: news.summary, category: news.is_breaking_news ? "خبر فوری" : "خبر شرکت", date: formatDate(dateValue), time: formatTime(dateValue), image: getNewsImage(news), heroImage: getNewsImage(news), source: "یوتا", location: "ایران", readTime: `${readMinutes} دقیقه مطالعه`, tags: news.is_breaking_news ? ["خبر فوری", "یوتا"] : ["خبر", "یوتا"], highlights: highlights.length ? highlights : [news.summary], lead: paragraphs[0]?.content || paragraphs[0]?.body || news.summary, quote: quoteBlock?.content || quoteBlock?.body, paragraphs: mappedParagraphs.length ? mappedParagraphs : [{ body: news.summary, image: getBlockImage(imageBlocks[0]) || undefined }] }; }

export function NewsDetail() {
  const { slug } = useParams();
  const [news, setNews] = useState<ViewNews | null>(null);
  const [relatedNews, setRelatedNews] = useState<ViewNews[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    let isMounted = true;
    setIsLoading(true);

    fetch(`${API_BASE_URL}/cms/news?limit=50`)
      .then((response) => {
        if (!response.ok) throw new Error("Failed to load news");
        return response.json();
      })
      .then((newsListData: ApiNews[]) => {
        if (!isMounted) return;
        const mappedList = Array.isArray(newsListData) ? newsListData.map(mapNews) : [];
        const mappedNews = mappedList.find((item) => item.slug === slug) || null;
        setNews(mappedNews);
        setRelatedNews(mappedList.filter((item) => item.slug !== slug).slice(0, 3));
      })
      .catch((error) => {
        console.error("News detail API error:", error);
        if (isMounted) {
          setNews(null);
          setRelatedNews([]);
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
          <h1 className="text-2xl font-semibold">در حال بارگذاری خبر...</h1>
        </div>
      </main>
    );
  }

  if (!news) {
    return (
      <main className="min-h-screen bg-background px-6 pt-36 text-foreground">
        <div className="mx-auto max-w-3xl rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-10 text-center backdrop-blur-xl">
          <h1 className="mb-4 text-2xl font-semibold">خبر پیدا نشد</h1>
          <p className="mb-8 text-sm leading-7 text-muted-foreground">
            خبری با این آدرس وجود ندارد. می‌توانید به صفحه اخبار برگردید.
          </p>
          <Link
            to="/news"
            className="inline-flex items-center gap-2 rounded-xl bg-[var(--brand-primary)] px-6 py-3 text-sm font-semibold text-background"
          >
            <ArrowRight className="h-4 w-4" />
            بازگشت به اخبار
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
            to="/news"
            className="mb-7 inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)] transition-all duration-300 hover:gap-3"
          >
            <ArrowRight className="h-4 w-4" />
            بازگشت به همه اخبار
          </Link>

          <div className="grid gap-9 lg:grid-cols-[1.08fr_0.92fr] lg:items-center">
            <motion.div
              initial={{ opacity: 0, x: 30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.7 }}
            >
              <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/70 px-4 py-2 text-xs font-medium text-[var(--brand-primary)] backdrop-blur-md">
                <Megaphone className="h-4 w-4" />
                {news.category}
              </div>

              <h1 className="mb-5 text-3xl font-semibold leading-tight md:text-5xl">
                {news.title}
              </h1>

              <p className="mb-7 text-base leading-8 text-muted-foreground md:text-lg">
                {news.summary}
              </p>

              <div className="flex flex-wrap gap-3 text-sm text-muted-foreground">
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                  {news.date}
                </span>
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <Clock3 className="h-4 w-4 text-[var(--brand-primary)]" />
                  {news.time}
                </span>
                <span className="inline-flex items-center gap-2 rounded-xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3">
                  <MapPin className="h-4 w-4 text-[var(--brand-primary)]" />
                  {news.location}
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
                  src={news.heroImage}
                  alt={news.title}
                  className="h-[360px] w-full object-cover md:h-[420px]"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-background/70 to-transparent" />
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      <section className="px-6 pb-20">
        <div className="mx-auto grid max-w-7xl gap-9 lg:grid-cols-[300px_1fr]">
          <aside className="hidden lg:block">
            <div className="sticky top-28 rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl">
              <h2 className="mb-5 text-base font-semibold">خلاصه خبر</h2>

              <div className="space-y-4 text-sm text-muted-foreground">
                <div>
                  <span className="mb-1 block text-foreground">منبع</span>
                  {news.source}
                </div>
                <div>
                  <span className="mb-1 block text-foreground">مکان</span>
                  {news.location}
                </div>
                <div>
                  <span className="mb-1 block text-foreground">زمان مطالعه</span>
                  {news.readTime}
                </div>
              </div>

              <div className="my-6 h-px bg-[var(--brand-primary-border)]" />

              <div className="mb-6 flex flex-wrap gap-2">
                {news.tags.map((tag) => (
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

          <article className="overflow-hidden rounded-[2rem] border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl md:p-9">
            <div className="mb-9 rounded-3xl border border-[var(--brand-primary-border)] bg-background/50 p-6">
              <h2 className="mb-5 text-lg font-semibold">نکات مهم خبر</h2>
              <div className="space-y-3">
                {news.highlights.map((highlight) => (
                  <div key={highlight} className="flex gap-3 text-sm leading-7 text-muted-foreground">
                    <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                    <span>{highlight}</span>
                  </div>
                ))}
              </div>
            </div>

            <p className="mb-9 text-base leading-9 text-muted-foreground md:text-lg">
              {news.lead}
            </p>

            {news.quote && (
              <div className="mb-9 rounded-3xl border border-[var(--brand-primary-border)] bg-gradient-to-l from-[var(--brand-primary)]/15 to-[var(--brand-secondary)]/15 p-6 md:p-8">
                <Quote className="mb-4 h-8 w-8 text-[var(--brand-primary)]" />
                <p className="text-lg font-medium leading-9 text-foreground">
                  {news.quote}
                </p>
              </div>
            )}

            <div className="space-y-10">
              {news.paragraphs.map((paragraph) => (
                <section key={paragraph.title ?? paragraph.body.slice(0, 20)}>
                  {paragraph.title && (
                    <h2 className="mb-4 text-2xl font-semibold leading-9">
                      {paragraph.title}
                    </h2>
                  )}
                  <p className="text-base leading-9 text-muted-foreground">
                    {paragraph.body}
                  </p>
                  {paragraph.image && (
                    <div className="mt-6 overflow-hidden rounded-3xl border border-[var(--brand-primary-border)]">
                      <img
                        src={paragraph.image}
                        alt={paragraph.title ?? news.title}
                        className="h-[320px] w-full object-cover"
                      />
                    </div>
                  )}
                </section>
              ))}
            </div>
          </article>
        </div>
      </section>

      <section className="border-t border-[var(--brand-primary-border)] px-6 py-16">
        <div className="mx-auto max-w-7xl">
          <div className="mb-8 flex items-center justify-between gap-6">
            <div>
              <h2 className="mb-3 text-2xl font-semibold">خبرهای مرتبط</h2>
              <p className="text-sm text-muted-foreground">
                چند خبر دیگر از رویدادها، محصول و پروژه‌های یوتا
              </p>
            </div>

            <Link
              to="/news"
              className="hidden items-center gap-2 text-sm font-medium text-[var(--brand-primary)] md:inline-flex"
            >
              همه اخبار
              <ArrowLeft className="h-4 w-4" />
            </Link>
          </div>

          <div className="grid gap-6 md:grid-cols-3">
            {relatedNews.map((item) => (
              <Link
                key={item.slug}
                to={`/news/${item.slug}`}
                className="group rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-6 backdrop-blur-xl transition-all duration-300 hover:-translate-y-1 hover:border-[var(--brand-primary)]"
              >
                <span className="mb-4 inline-block rounded-full bg-[var(--brand-primary)]/10 px-3 py-1 text-xs text-[var(--brand-primary)]">
                  {item.category}
                </span>
                <h3 className="mb-3 text-lg font-semibold leading-8 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                  {item.title}
                </h3>
                <p className="mb-5 text-sm leading-7 text-muted-foreground">
                  {item.summary}
                </p>
                <span className="inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                  جزئیات خبر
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
