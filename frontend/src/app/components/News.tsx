import { motion, useInView } from "motion/react";
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import { ArrowLeft, CalendarDays, Clock3, Newspaper, Radio } from "lucide-react";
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

export function News() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const [newsItems, setNewsItems] = useState<ViewNews[]>([]);

  useEffect(() => {
    let isMounted = true;
    fetch(`${API_BASE_URL}/cms/news?limit=4`)
      .then((response) => {
        if (!response.ok) throw new Error("Failed to load news");
        return response.json();
      })
      .then((data: ApiNews[]) => {
        if (isMounted) setNewsItems(Array.isArray(data) ? data.map(mapNews).slice(0, 4) : []);
      })
      .catch((error) => {
        console.error("News API error:", error);
        if (isMounted) setNewsItems([]);
      });
    return () => { isMounted = false; };
  }, []);

  const latestNews = newsItems.slice(0, 4);
  const leadNews = latestNews[0];
  const sideNews = latestNews.slice(1);

  if (!leadNews) return null;

  return (
    <section
      id="news"
      ref={ref}
      className="relative overflow-hidden bg-background px-6 py-20 text-foreground"
    >
      <div className="absolute right-0 top-12 h-72 w-72 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />
      <div className="absolute bottom-0 left-0 h-80 w-80 rounded-full bg-[var(--brand-secondary)]/10 blur-3xl" />

      <div className="relative z-10 mx-auto max-w-7xl">
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.65 }}
          className="mb-10 flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between"
        >
          <div className="max-w-3xl">
            <div className="mb-4 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/60 px-4 py-2 text-xs font-medium text-[var(--brand-primary)] backdrop-blur-md">
              <Radio className="h-4 w-4" />
              تازه‌ترین اخبار یوتا
            </div>

            <h2 className="mb-4 text-2xl font-semibold leading-tight md:text-4xl">
              خبرهای کوتاه، رسمی و قابل پیگیری از فعالیت‌های یوتا
            </h2>

            <p className="max-w-2xl text-sm leading-7 text-muted-foreground md:text-base">
              بخش اخبار برای اطلاع‌رسانی سریع درباره رویدادها، به‌روزرسانی‌ها،
              گزارش پروژه‌ها و خبرهای رسمی گروه هوش مصنوعی یوتا طراحی شده است.
            </p>
          </div>

          <Link
            to="/news"
            className="group inline-flex w-fit items-center gap-3 rounded-xl border border-[var(--brand-primary-border)] bg-card/70 px-5 py-3 text-sm font-medium text-[var(--brand-primary)] backdrop-blur-md transition-all duration-300 hover:border-[var(--brand-primary)] hover:bg-[var(--brand-primary)] hover:text-background"
          >
            مشاهده همه اخبار
            <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
          </Link>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 24 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.65, delay: 0.08 }}
          className="mb-6 flex items-center gap-3 overflow-hidden rounded-2xl border border-[var(--brand-primary-border)] bg-card/60 px-4 py-3 backdrop-blur-xl"
        >
          <span className="shrink-0 rounded-lg bg-[var(--brand-primary)] px-3 py-1.5 text-xs font-semibold text-background">
            فوری
          </span>
          <p className="line-clamp-1 text-sm text-muted-foreground">
            {leadNews.title} — {leadNews.summary}
          </p>
        </motion.div>

        <div className="grid gap-6 lg:grid-cols-[1.25fr_0.75fr]">
          <motion.article
            initial={{ opacity: 0, x: 28 }}
            animate={isInView ? { opacity: 1, x: 0 } : {}}
            transition={{ duration: 0.7, delay: 0.12 }}
            className="group overflow-hidden rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 backdrop-blur-xl transition-all duration-500 hover:border-[var(--brand-primary)]"
          >
            <Link to={`/news/${leadNews.slug}`} className="block h-full">
              <div className="relative h-80 overflow-hidden md:h-[420px]">
                <img
                  src={leadNews.image}
                  alt={leadNews.title}
                  className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-105"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-background via-background/45 to-transparent" />
                <div className="absolute right-5 top-5 rounded-full border border-white/15 bg-background/65 px-4 py-2 text-xs font-medium text-foreground backdrop-blur-md">
                  {leadNews.category}
                </div>
                <div className="absolute bottom-0 right-0 left-0 p-6 md:p-8">
                  <div className="mb-4 flex flex-wrap gap-3 text-xs text-muted-foreground">
                    <span className="inline-flex items-center gap-1">
                      <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                      {leadNews.date}
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <Clock3 className="h-4 w-4 text-[var(--brand-primary)]" />
                      {leadNews.time}
                    </span>
                  </div>
                  <h3 className="mb-3 max-w-3xl text-2xl font-semibold leading-9 transition-colors duration-300 group-hover:text-[var(--brand-primary)] md:text-3xl">
                    {leadNews.title}
                  </h3>
                  <p className="max-w-2xl text-sm leading-7 text-muted-foreground md:text-base">
                    {leadNews.summary}
                  </p>
                </div>
              </div>
            </Link>
          </motion.article>

          <div className="space-y-4">
            {sideNews.map((item, index) => (
              <motion.article
                key={item.slug}
                initial={{ opacity: 0, x: -24 }}
                animate={isInView ? { opacity: 1, x: 0 } : {}}
                transition={{ duration: 0.65, delay: 0.18 + index * 0.08 }}
                className="group rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 p-4 backdrop-blur-xl transition-all duration-300 hover:-translate-y-1 hover:border-[var(--brand-primary)]"
              >
                <Link to={`/news/${item.slug}`} className="grid gap-4 sm:grid-cols-[130px_1fr]">
                  <div className="relative h-32 overflow-hidden rounded-2xl sm:h-full">
                    <img
                      src={item.image}
                      alt={item.title}
                      className="h-full w-full object-cover transition-transform duration-500 group-hover:scale-110"
                    />
                  </div>
                  <div>
                    <span className="mb-2 inline-block text-xs font-medium text-[var(--brand-primary)]">
                      {item.category}
                    </span>
                    <h3 className="mb-2 text-base font-semibold leading-7 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                      {item.title}
                    </h3>
                    <p className="mb-3 line-clamp-2 text-xs leading-6 text-muted-foreground">
                      {item.summary}
                    </p>
                    <div className="flex items-center justify-between text-xs text-muted-foreground">
                      <span>{item.date}</span>
                      <span className="inline-flex items-center gap-1 text-[var(--brand-primary)]">
                        ادامه خبر
                        <ArrowLeft className="h-3.5 w-3.5 transition-transform duration-300 group-hover:-translate-x-1" />
                      </span>
                    </div>
                  </div>
                </Link>
              </motion.article>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
