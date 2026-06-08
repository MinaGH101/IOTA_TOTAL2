import { motion, useInView } from "motion/react";
import { useRef } from "react";
import { Link } from "react-router";
import { ArrowLeft, CalendarDays, Clock, Sparkles } from "lucide-react";
import { articles } from "./articleData";

export function Articles() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const featuredArticles = articles.slice(0, 3);

  return (
    <section
      id="articles"
      ref={ref}
      className="relative overflow-hidden bg-background px-6 py-20"
    >
      <div className="absolute left-0 top-20 h-72 w-72 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />
      <div className="absolute bottom-10 right-0 h-96 w-96 rounded-full bg-[var(--brand-secondary)]/10 blur-3xl" />

      <div className="relative z-10 mx-auto max-w-7xl">
        <motion.div
          initial={{ opacity: 0, y: 35 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.7 }}
          className="mb-12 flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between"
        >
          <div className="max-w-3xl">
            <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/60 px-4 py-2 text-xs text-[var(--brand-primary)] backdrop-blur-md">
              <Sparkles className="h-4 w-4" />
              مقالات و بینش‌های صنعتی
            </div>

            <h2 className="mb-5 text-2xl font-semibold leading-tight text-foreground md:text-4xl">
              تازه‌ترین مقاله‌های گروه هوش مصنوعی یوتا
            </h2>

            <p className="max-w-2xl text-sm leading-8 text-muted-foreground md:text-base">
              محتوای تخصصی درباره هوش مصنوعی صنعتی، تحلیل داده، دوقلوی دیجیتال
              و بهینه‌سازی فرآیندها برای مدیران و تیم‌های فنی.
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

        <div className="grid gap-6 lg:grid-cols-3">
          {featuredArticles.map((article, index) => (
            <motion.article
              key={article.slug}
              initial={{ opacity: 0, y: 40 }}
              animate={isInView ? { opacity: 1, y: 0 } : {}}
              transition={{ duration: 0.7, delay: index * 0.12 }}
              className="group relative overflow-hidden rounded-3xl border border-[var(--brand-primary-border)] bg-card/70 shadow-xl shadow-black/10 backdrop-blur-xl transition-all duration-500 hover:-translate-y-2 hover:border-[var(--brand-primary)]"
            >
              <Link to={`/articles/${article.slug}`} className="block">
                <div className="relative h-56 overflow-hidden">
                  <img
                    src={article.image}
                    alt={article.title}
                    className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-110"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-background via-background/35 to-transparent" />
                  <div className="absolute right-5 top-5 rounded-full border border-white/15 bg-background/60 px-4 py-2 text-xs font-medium text-foreground backdrop-blur-md">
                    {article.category}
                  </div>
                </div>

                <div className="p-6">
                  <div className="mb-4 flex flex-wrap items-center gap-4 text-xs text-muted-foreground">
                    <span className="inline-flex items-center gap-1">
                      <CalendarDays className="h-4 w-4 text-[var(--brand-primary)]" />
                      {article.date}
                    </span>
                    <span className="inline-flex items-center gap-1">
                      <Clock className="h-4 w-4 text-[var(--brand-primary)]" />
                      {article.readTime}
                    </span>
                  </div>

                  <h3 className="mb-4 text-lg font-semibold leading-8 text-foreground transition-colors duration-300 group-hover:text-[var(--brand-primary)]">
                    {article.title}
                  </h3>

                  <p className="mb-6 line-clamp-3 text-sm leading-7 text-muted-foreground">
                    {article.excerpt}
                  </p>

                  <div className="flex items-center justify-between border-t border-[var(--brand-primary-border)] pt-5">
                    <span className="text-sm text-muted-foreground">
                      {article.author}
                    </span>

                    <span className="inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)]">
                      خواندن مقاله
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
  );
}
