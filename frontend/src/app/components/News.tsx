import { motion, useInView } from "motion/react";
import { useRef } from "react";
import { Link } from "react-router";
import { ArrowLeft, CalendarDays, Clock3, Newspaper, Radio } from "lucide-react";
import { newsItems } from "./newsData";

export function News() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const latestNews = newsItems.slice(0, 4);
  const leadNews = latestNews[0];
  const sideNews = latestNews.slice(1);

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
