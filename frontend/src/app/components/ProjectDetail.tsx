import { useEffect, useMemo, useState } from "react";
import { motion } from "motion/react";
import { Link, useParams } from "react-router";
import {
  ArrowRight,
  CheckCircle2,
  CalendarDays,
  MapPin,
  UserRound,
  Star,
} from "lucide-react";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const BACKEND_BASE_URL = API_BASE_URL.replace(/\/api\/v1\/?$/, "");

type MediaAsset = {
  id: string;
  file_name: string;
  original_name: string;
  file_url: string;
  storage_provider: string;
  mime_type: string;
  file_size: number;
  width?: number | null;
  height?: number | null;
  duration_seconds?: number | null;
  metadata?: Record<string, unknown> | null;
  alt_text?: string | null;
  uploaded_by?: string | null;
  created_at: string;
};

type ContentBlock = {
  type?: string;
  title?: string;
  text?: string;
  src?: string;
  alt?: string;
  caption?: string;
  items?: string[];
  [key: string]: unknown;
};

type IotaProject = {
  id: string;
  title: string;
  slug: string;
  description: string;
  challenge?: string | null;
  solution?: string | null;
  results?: string | null;
  location?: string | null;
  completion_date?: string | null;
  client_name?: string | null;
  is_featured?: boolean;
  is_published?: boolean;
  content_blocks?: ContentBlock[];
  seo_metadata?: Record<string, unknown>;
  cover_image_id?: string | null;
  cover_image?: MediaAsset | null;
  created_at: string;
  updated_at: string;
};

function buildAssetUrl(fileUrl?: string | null) {
  if (!fileUrl) return "";

  if (fileUrl.startsWith("http://") || fileUrl.startsWith("https://")) {
    return fileUrl;
  }

  return `${BACKEND_BASE_URL}${fileUrl.startsWith("/") ? fileUrl : `/${fileUrl}`}`;
}

function formatPersianDate(date?: string | null) {
  if (!date) return "";

  try {
    return new Intl.DateTimeFormat("fa-IR", {
      year: "numeric",
      month: "long",
      day: "numeric",
    }).format(new Date(date));
  } catch {
    return date;
  }
}

function splitResults(results?: string | null) {
  if (!results) return [];

  return results
    .split(/\n|،|;/)
    .map((item) => item.trim())
    .filter(Boolean);
}

function renderContentBlock(block: ContentBlock, index: number) {
  const type = block.type || "paragraph";

  if (type === "heading") {
    return (
      <h2
        key={index}
        className="mt-10 text-2xl font-medium leading-[1.7] text-foreground"
      >
        {block.title}
      </h2>
    );
  }

  if (type === "paragraph") {
    return (
      <p
        key={index}
        className="text-base leading-9 text-muted-foreground md:text-lg"
      >
        {block.text}
      </p>
    );
  }

  if (type === "image") {
    const imageSrc = buildAssetUrl(block.src);

    if (!imageSrc) return null;

    return (
      <figure key={index} className="my-8 overflow-hidden rounded-2xl">
        <img
          src={imageSrc}
          alt={block.alt || block.caption || "تصویر پروژه"}
          className="w-full object-cover"
        />
        {block.caption ? (
          <figcaption className="mt-3 text-center text-sm text-muted-foreground">
            {block.caption}
          </figcaption>
        ) : null}
      </figure>
    );
  }

  if (type === "list" && Array.isArray(block.items)) {
    return (
      <ul key={index} className="space-y-4">
        {block.items.map((item) => (
          <li key={item} className="flex items-start gap-3">
            <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
            <span className="leading-8 text-muted-foreground">{item}</span>
          </li>
        ))}
      </ul>
    );
  }

  return null;
}

export function ProjectDetail() {
  const { slug } = useParams();

  const [project, setProject] = useState<IotaProject | null>(null);
  const [relatedProjects, setRelatedProjects] = useState<IotaProject[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const coverImageUrl = useMemo(() => {
    return buildAssetUrl(project?.cover_image?.file_url);
  }, [project]);

  const resultItems = useMemo(() => {
    return splitResults(project?.results);
  }, [project]);

  useEffect(() => {
    if (!slug) {
      setError("آدرس پروژه نامعتبر است.");
      setLoading(false);
      return;
    }

    const controller = new AbortController();

    async function fetchProject() {
      try {
        setLoading(true);
        setError("");

        const projectResponse = await fetch(
          `${API_BASE_URL}/projects/portfolio/${slug}`,
          {
            signal: controller.signal,
          }
        );

        if (!projectResponse.ok) {
          throw new Error("پروژه پیدا نشد.");
        }

        const projectData: IotaProject = await projectResponse.json();
        setProject(projectData);

        const relatedResponse = await fetch(
          `${API_BASE_URL}/projects/portfolio?limit=4`,
          {
            signal: controller.signal,
          }
        );

        if (relatedResponse.ok) {
          const relatedData: IotaProject[] = await relatedResponse.json();

          setRelatedProjects(
            relatedData
              .filter((item) => item.slug !== projectData.slug)
              .slice(0, 3)
          );
        }
      } catch (err) {
        if (err instanceof DOMException && err.name === "AbortError") return;

        setError(
          err instanceof Error
            ? err.message
            : "خطایی در دریافت اطلاعات پروژه رخ داد."
        );
      } finally {
        setLoading(false);
      }
    }

    fetchProject();

    return () => controller.abort();
  }, [slug]);

  if (loading) {
    return (
      <main
        dir="rtl"
        className="flex min-h-screen items-center justify-center bg-background px-6 text-center"
      >
        <div>
          <div className="mx-auto h-12 w-12 animate-spin rounded-full border-2 border-[var(--brand-primary)] border-t-transparent" />
          <p className="mt-6 text-muted-foreground">
            در حال دریافت اطلاعات پروژه...
          </p>
        </div>
      </main>
    );
  }

  if (error || !project) {
    return (
      <main
        dir="rtl"
        className="min-h-screen bg-background px-6 pt-36 text-center"
      >
        <h1 className="text-3xl font-medium text-foreground">
          پروژه پیدا نشد
        </h1>

        <p className="mx-auto mt-4 max-w-xl leading-8 text-muted-foreground">
          {error ||
            "پروژه‌ای با این آدرس وجود ندارد. می‌توانید به بخش پروژه‌ها برگردید و یکی از نمونه‌ها را انتخاب کنید."}
        </p>

        <Link
          to="/#projects"
          className="mt-8 inline-flex items-center gap-2 rounded-lg border border-[var(--brand-primary)] px-6 py-3 text-sm font-medium text-[var(--brand-primary)] transition-all duration-300 hover:bg-[var(--brand-primary-soft)]"
        >
          <ArrowRight className="h-4 w-4" />
          بازگشت به پروژه‌ها
        </Link>
      </main>
    );
  }

  return (
    <main dir="rtl" className="bg-background text-foreground">
      <section className="relative min-h-[78vh] overflow-hidden pt-20">
        <div className="absolute inset-0">
          {coverImageUrl ? (
            <img
              src={coverImageUrl}
              alt={project.cover_image?.alt_text || project.title}
              className="h-full w-full object-cover opacity-55 light-theme:opacity-35"
            />
          ) : (
            <div className="h-full w-full bg-[radial-gradient(circle_at_25%_35%,var(--brand-primary-soft),transparent_32%),radial-gradient(circle_at_80%_65%,var(--brand-secondary-soft),transparent_34%)]" />
          )}

          <div className="absolute inset-0 bg-gradient-to-b from-background/80 via-background/68 to-background" />
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_25%_35%,var(--brand-primary-soft),transparent_32%),radial-gradient(circle_at_80%_65%,var(--brand-secondary-soft),transparent_34%)]" />
        </div>

        <div className="relative z-10 mx-auto flex min-h-[78vh] max-w-7xl flex-col justify-end px-6 pb-20">
          <motion.div
            initial={{ opacity: 0, y: 26 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.75 }}
          >
            <Link
              to="/#projects"
              className="mb-8 inline-flex items-center gap-2 text-sm font-medium text-[var(--brand-primary)] transition-opacity hover:opacity-80"
            >
              <ArrowRight className="h-4 w-4" />
              بازگشت به پروژه‌ها
            </Link>

            {project.is_featured ? (
              <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-background/60 px-5 py-2 text-sm font-medium text-[var(--brand-primary)] backdrop-blur-sm">
                <Star className="h-4 w-4" />
                پروژه شاخص
              </div>
            ) : null}

            <h1 className="max-w-4xl text-4xl font-medium leading-[1.4] text-foreground md:text-6xl">
              {project.title}
            </h1>

            <p className="mt-6 max-w-3xl text-base leading-9 text-muted-foreground md:text-lg">
              {project.description}
            </p>
          </motion.div>
        </div>
      </section>

      <section className="relative overflow-hidden py-24">
        <div className="absolute inset-0 opacity-20">
          <div className="absolute right-1/4 top-0 h-96 w-96 rounded-full bg-[var(--brand-primary-soft)] blur-[120px]" />
          <div className="absolute bottom-0 left-1/4 h-96 w-96 rounded-full bg-[var(--brand-secondary-soft)] blur-[120px]" />
        </div>

        <div className="relative z-10 mx-auto grid max-w-7xl grid-cols-1 gap-10 px-6 lg:grid-cols-[1.1fr_0.9fr]">
          <div className="space-y-8">
            <motion.div
              initial={{ opacity: 0, y: 24 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.7 }}
              viewport={{ once: true }}
              className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
            >
              <h2 className="mb-4 text-2xl font-medium text-foreground">
                توضیح پروژه
              </h2>

              <p className="leading-9 text-muted-foreground">
                {project.description}
              </p>
            </motion.div>

            {project.challenge ? (
              <motion.div
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: 0.08 }}
                viewport={{ once: true }}
                className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
              >
                <h2 className="mb-4 text-2xl font-medium text-foreground">
                  چالش
                </h2>

                <p className="leading-9 text-muted-foreground">
                  {project.challenge}
                </p>
              </motion.div>
            ) : null}

            {project.solution ? (
              <motion.div
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: 0.16 }}
                viewport={{ once: true }}
                className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
              >
                <h2 className="mb-4 text-2xl font-medium text-foreground">
                  راهکار iota
                </h2>

                <p className="leading-9 text-muted-foreground">
                  {project.solution}
                </p>
              </motion.div>
            ) : null}

            {Array.isArray(project.content_blocks) &&
            project.content_blocks.length > 0 ? (
              <motion.div
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: 0.24 }}
                viewport={{ once: true }}
                className="space-y-6 rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
              >
                {project.content_blocks.map((block, index) =>
                  renderContentBlock(block, index)
                )}
              </motion.div>
            ) : null}
          </div>

          <aside className="space-y-8">
            <motion.div
              initial={{ opacity: 0, y: 24 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.7 }}
              viewport={{ once: true }}
              className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
            >
              <h2 className="mb-5 text-xl font-medium text-foreground">
                اطلاعات پروژه
              </h2>

              <div className="space-y-5 text-sm">
                {project.client_name ? (
                  <div className="flex gap-3">
                    <UserRound className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                    <div>
                      <div className="text-muted-foreground">کارفرما</div>
                      <div className="mt-1 text-foreground">
                        {project.client_name}
                      </div>
                    </div>
                  </div>
                ) : null}

                {project.location ? (
                  <div className="flex gap-3">
                    <MapPin className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                    <div>
                      <div className="text-muted-foreground">موقعیت</div>
                      <div className="mt-1 text-foreground">
                        {project.location}
                      </div>
                    </div>
                  </div>
                ) : null}

                {project.completion_date ? (
                  <div className="flex gap-3">
                    <CalendarDays className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                    <div>
                      <div className="text-muted-foreground">تاریخ تکمیل</div>
                      <div className="mt-1 text-foreground">
                        {formatPersianDate(project.completion_date)}
                      </div>
                    </div>
                  </div>
                ) : null}

                <div>
                  <div className="text-muted-foreground">وضعیت انتشار</div>
                  <div className="mt-1 text-[var(--brand-primary)]">
                    {project.is_published ? "منتشر شده" : "پیش‌نویس"}
                  </div>
                </div>
              </div>
            </motion.div>

            {project.results ? (
              <motion.div
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: 0.08 }}
                viewport={{ once: true }}
                className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-7 backdrop-blur-xl light-theme:bg-white/80"
              >
                <h2 className="mb-5 text-xl font-medium text-foreground">
                  نتایج کلیدی
                </h2>

                {resultItems.length > 1 ? (
                  <div className="space-y-4">
                    {resultItems.map((result) => (
                      <div key={result} className="flex items-start gap-3">
                        <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                        <span className="text-sm leading-7 text-muted-foreground">
                          {result}
                        </span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <p className="text-sm leading-8 text-muted-foreground">
                    {project.results}
                  </p>
                )}
              </motion.div>
            ) : null}

            {coverImageUrl ? (
              <motion.div
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.7, delay: 0.16 }}
                viewport={{ once: true }}
                className="overflow-hidden rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 backdrop-blur-xl light-theme:bg-white/80"
              >
                <img
                  src={coverImageUrl}
                  alt={project.cover_image?.alt_text || project.title}
                  className="h-72 w-full object-cover"
                />
              </motion.div>
            ) : null}
          </aside>
        </div>
      </section>

      {relatedProjects.length > 0 ? (
        <section className="bg-card/40 py-24">
          <div className="mx-auto max-w-7xl px-6">
            <h2 className="mb-10 text-3xl font-medium text-foreground">
              پروژه‌های مرتبط
            </h2>

            <div className="grid grid-cols-1 gap-6 md:grid-cols-3">
              {relatedProjects.map((item) => {
                const imageUrl = buildAssetUrl(item.cover_image?.file_url);

                return (
                  <Link
                    key={item.slug}
                    to={`/projects/${item.slug}`}
                    className="group overflow-hidden rounded-2xl bg-card transition-transform duration-300 hover:-translate-y-2"
                  >
                    <div className="relative h-56 overflow-hidden">
                      {imageUrl ? (
                        <img
                          src={imageUrl}
                          alt={item.cover_image?.alt_text || item.title}
                          className="h-full w-full object-cover transition-transform duration-500 group-hover:scale-110"
                        />
                      ) : (
                        <div className="h-full w-full bg-[radial-gradient(circle_at_25%_35%,var(--brand-primary-soft),transparent_32%),radial-gradient(circle_at_80%_65%,var(--brand-secondary-soft),transparent_34%)]" />
                      )}

                      <div className="absolute inset-0 bg-gradient-to-t from-card to-transparent" />
                    </div>

                    <div className="p-5">
                      <div className="mb-2 text-xs font-medium text-[var(--brand-primary)]">
                        {item.client_name || item.location || "پروژه iota"}
                      </div>

                      <h3 className="text-lg font-medium leading-8 text-foreground">
                        {item.title}
                      </h3>

                      <p className="mt-3 line-clamp-3 text-sm leading-7 text-muted-foreground">
                        {item.description}
                      </p>
                    </div>
                  </Link>
                );
              })}
            </div>
          </div>
        </section>
      ) : null}
    </main>
  );
}