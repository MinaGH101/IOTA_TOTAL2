import { motion } from "motion/react";
import { useEffect, useState } from "react";
import { Link } from "react-router";
import { ArrowLeft, CalendarDays, Clock3, Filter, Newspaper, Search } from "lucide-react";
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

const categories = ["همه", "خبر شرکت", "رویداد", "گزارش پروژه", "محصول"];

export function AllNews() {
  const [newsItems, setNewsItems] = useState<ViewNews[]>([]);

  useEffect(() => {
    let isMounted = true;
    fetch(`${API_BASE_URL}/cms/news?limit=50`)
      .then((response) => {
        if (!response.ok) throw new Error("Failed to load news");
        return response.json();
      })
      .then((data: ApiNews[]) => {
        if (isMounted) setNewsItems(Array.isArray(data) ? data.map(mapNews) : []);
      })
      .catch((error) => {
        console.error("News API error:", error);
        if (isMounted) setNewsItems([]);
      });
    return () => { isMounted = false; };
  }, []);
  return (
    <main className="min-h-screen bg-background pt-28 text-foreground">
      <section className="relative overflow-hidden px-6 py-16">
        <div className="absolute left-10 top-16 h-72 w-72 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />
        <div className="absolute bottom-0 right-0 h-96 w-96 rounded-full bg-[var(--brand-secondary)]/10 blur-3xl" />

        <div className="relative z-10 mx-auto max-w-7xl">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7 }}
            className="mb-12 text-center"
          >
            <div className="mb-4 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/70 px-4 py-2 text-xs font-medium text-[var(--brand-primary)] backdrop-blur-md">
              <Newspaper className="h-4 w-4" />
              آرشیو اخبار یوتا
            </div>

            <h1 className="mx-auto mb-5 max-w-4xl text-3xl font-semibold leading-tight md:text-5xl">
              آخرین اطلاعیه‌ها، رویدادها و گزارش‌های رسمی یوتا
            </h1>

            <p className="mx-auto max-w-3xl text-sm leading-7 text-muted-foreground md:text-base">
              خبرها و اطلاعیه‌های رسمی یوتا اکنون مستقیماً از API اخبار خوانده می‌شوند.
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 22 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.65, delay: 0.1 }}
            className="mb-10 rounded-3xl border border-[var(--brand-primary-border)] bg-card/60 p-4 backdrop-blur-xl"
          >
            <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
              <div className="flex flex-1 items-center gap-3 rounded-2xl border border-[var(--brand-primary-border)] bg-background/50 px-5 py-4">
                <Search className="h-5 w-5 text-[var(--brand-primary)]" />
                <span className="text-sm text-muted-foreground">
                  جستجوی عنوان، دسته‌بندی یا منبع خبر بعداً با API فعال می‌شود
                </span>
              </div>

              <div className="flex flex-wrap items-center gap-2">
                <Filter className="h-4 w-4 text-[var(--brand-primary)]" />
                {categories.map((item) => (
                  <span
                    key={item}
                    className="rounded-xl border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-xs font-medium text-muted-foreground"
                  >
                    {item}
                  </span>
                ))}
              </div>
            </div>
          </motion.div>

          <div className="grid gap-6 lg:grid-cols-2">
            {newsItems.map((item, index) => (
              <motion.article
                key={item.slug}
                initial={{ opacity: 0, y: 28 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.65, delay: index * 0.07 }}
                className="group overflow-hidden rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 backdrop-blur-xl transition-all duration-300 hover:-translate-y-1 hover:border-[var(--brand-primary)]"
              >
                <Link to={`/news/${item.slug}`} className="grid h-full gap-0 md:grid-cols-[220px_1fr]">
                  <div className="relative h-56 overflow-hidden md:h-full">
                    <img
                      src={item.image}
                      alt={item.title}
                      className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-110"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-background/60 to-transparent md:hidden" />
                  </div>

                  <div className="flex flex-col p-6">
                    <div className="mb-4 flex flex-wrap items-center gap-3 text-xs text-muted-foreground">
                      <span className="rounded-full bg-[var(--brand-primary)]/10 px-3 py-1 text-[var(--brand-primary)]">
                        {item.category}
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                        {item.date}
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <Clock3 className="h-4 w-4 text-[var(--brand-primary)]" />
                        {item.time}
                      </span>
                    </div>

                    <h2 className="mb-3 text-xl font-semibold leading-8 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                      {item.title}
                    </h2>

                    <p className="mb-5 flex-1 text-sm leading-7 text-muted-foreground">
                      {item.summary}
                    </p>

                    <div className="flex items-center justify-between border-t border-[var(--brand-primary-border)] pt-4 text-xs text-muted-foreground">
                      <span>{item.source}</span>
                      <span className="inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                        جزئیات خبر
                        <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
                      </span>
                    </div>
                  </div>
                </Link>
              </motion.article>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
