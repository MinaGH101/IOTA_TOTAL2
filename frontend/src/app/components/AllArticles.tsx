import { motion } from "motion/react";
import { Link } from "react-router";
import {
  ArrowLeft,
  BookOpen,
  CalendarDays,
  Clock,
  Search,
  Sparkles,
} from "lucide-react";
import { articles } from "./articleData";

export function AllArticles() {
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
            <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/70 px-4 py-2 text-xs text-[var(--brand-primary)] backdrop-blur-md">
              <BookOpen className="h-4 w-4" />
              مرکز مقالات یوتا
            </div>

            <h1 className="mx-auto mb-6 max-w-4xl text-3xl font-semibold leading-tight md:text-5xl">
              دانش، تجربه و تحلیل‌های کاربردی برای صنعت هوشمند
            </h1>

            <p className="mx-auto max-w-3xl text-sm leading-8 text-muted-foreground md:text-base">
              این صفحه بعداً می‌تواند مستقیماً به API متصل شود. فعلاً داده‌ها از
              فایل articleData.ts خوانده می‌شوند.
            </p>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 22 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.15 }}
            className="mb-10 rounded-3xl border border-[var(--brand-primary-border)] bg-card/60 p-4 backdrop-blur-xl"
          >
            <div className="flex flex-col gap-4 md:flex-row md:items-center">
              <div className="flex flex-1 items-center gap-3 rounded-2xl border border-[var(--brand-primary-border)] bg-background/50 px-5 py-4">
                <Search className="h-5 w-5 text-[var(--brand-primary)]" />
                <span className="text-sm text-muted-foreground">
                  جستجوی مقالات، دسته‌بندی‌ها و موضوعات بعداً با API فعال می‌شود
                </span>
              </div>

              <div className="flex flex-wrap gap-2">
                {["همه", "هوش مصنوعی", "دوقلوی دیجیتال", "پایش تجهیزات"].map(
                  (item) => (
                    <span
                      key={item}
                      className="rounded-xl border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-sm text-muted-foreground"
                    >
                      {item}
                    </span>
                  )
                )}
              </div>
            </div>
          </motion.div>

          <div className="grid gap-7 md:grid-cols-2 lg:grid-cols-3">
            {articles.map((article, index) => (
              <motion.article
                key={article.slug}
                initial={{ opacity: 0, y: 30 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: index * 0.08 }}
                className="group overflow-hidden rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 backdrop-blur-xl transition-all duration-500 hover:-translate-y-2 hover:border-[var(--brand-primary)]"
              >
                <Link to={`/articles/${article.slug}`} className="block">
                  <div className="relative h-56 overflow-hidden">
                    <img
                      src={article.image}
                      alt={article.title}
                      className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-110"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-background/95 via-background/30 to-transparent" />
                    <div className="absolute bottom-5 right-5 rounded-full bg-[var(--brand-primary)] px-4 py-2 text-xs font-medium text-background">
                      {article.category}
                    </div>
                  </div>

                  <div className="p-6">
                    <div className="mb-4 flex flex-wrap gap-4 text-xs text-muted-foreground">
                      <span className="inline-flex items-center gap-1">
                        <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                        {article.date}
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <Clock className="h-4 w-4 text-[var(--brand-primary)]" />
                        {article.readTime}
                      </span>
                    </div>

                    <h2 className="mb-4 text-lg font-semibold leading-8 transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                      {article.title}
                    </h2>

                    <p className="mb-6 text-sm leading-7 text-muted-foreground">
                      {article.excerpt}
                    </p>

                    <div className="flex flex-wrap gap-2">
                      {article.tags.slice(0, 3).map((tag) => (
                        <span
                          key={tag}
                          className="rounded-full border border-[var(--brand-primary-border)] px-3 py-1 text-xs text-muted-foreground"
                        >
                          {tag}
                        </span>
                      ))}
                    </div>

                    <div className="mt-6 inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                      مشاهده مقاله
                      <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
                    </div>
                  </div>
                </Link>
              </motion.article>
            ))}
          </div>

          <div className="mt-14 rounded-3xl border border-[var(--brand-primary-border)] bg-gradient-to-l from-[var(--brand-primary)]/15 to-[var(--brand-secondary)]/15 p-8 text-center backdrop-blur-xl">
            <Sparkles className="mx-auto mb-4 h-8 w-8 text-[var(--brand-primary)]" />
            <h2 className="mb-3 text-xl font-semibold">
              آماده اتصال به API مقالات
            </h2>
            <p className="mx-auto max-w-2xl text-sm leading-7 text-muted-foreground">
              بعداً فقط کافی است داده‌های articleData.ts را با خروجی API جایگزین
              کنید و همین طراحی برای همه مقالات حفظ می‌شود.
            </p>
          </div>
        </div>
      </section>
    </main>
  );
}
