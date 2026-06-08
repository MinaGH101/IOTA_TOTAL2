import { motion } from "motion/react";
import { Link } from "react-router";
import { ArrowLeft, CalendarDays, Clock3, Filter, Newspaper, Search } from "lucide-react";
import { newsItems } from "./newsData";

const categories = ["همه", "خبر شرکت", "رویداد", "گزارش پروژه", "محصول"];

export function AllNews() {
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
              این صفحه برای اتصال به API اخبار آماده است. فعلاً خبرها از فایل
              newsData.ts خوانده می‌شوند و بعداً می‌توانید آن را با داده واقعی جایگزین کنید.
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
