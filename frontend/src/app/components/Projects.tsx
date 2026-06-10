import { motion } from "motion/react";
import { useInView } from "motion/react";
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import { ArrowLeft } from "lucide-react";
import contactImage from "../../assets/sd.png";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const BACKEND_BASE_URL = API_BASE_URL.replace(/\/api\/v1\/?$/, "");

const PROJECTS_API_URL = `${API_BASE_URL}/projects/portfolio?skip=0&limit=20`;

type MediaAssetResponse = {
  file_url: string;
  alt_text?: string | null;
};

type IotaProjectResponse = {
  id: string;
  title: string;
  description: string;
  slug: string;
  location?: string | null;
  completion_date?: string | null;
  client_name?: string | null;
  is_featured?: boolean;
  cover_image?: MediaAssetResponse | null;
};

const getProjectImage = (project: IotaProjectResponse) => {
  const imageUrl = project.cover_image?.file_url;

  if (!imageUrl) {
    return contactImage;
  }

  if (imageUrl.startsWith("http://") || imageUrl.startsWith("https://")) {
    return imageUrl;
  }

  return `${BACKEND_BASE_URL}${imageUrl.startsWith("/") ? "" : "/"}${imageUrl}`;
};

const formatProjectDate = (date?: string | null) => {
  if (!date) {
    return "";
  }

  return new Intl.DateTimeFormat("fa-IR", {
    year: "numeric",
    month: "long",
    day: "numeric",
  }).format(new Date(date));
};

export function Projects() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);
  const [projects, setProjects] = useState<IotaProjectResponse[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [hasError, setHasError] = useState(false);

  useEffect(() => {
    let isMounted = true;

    const fetchProjects = async () => {
      try {
        setIsLoading(true);
        setHasError(false);

        const response = await fetch(PROJECTS_API_URL);

        if (!response.ok) {
          throw new Error("Failed to fetch projects");
        }

        const data = (await response.json()) as IotaProjectResponse[];

        if (isMounted) {
          setProjects(Array.isArray(data) ? data : []);
        }
      } catch (error) {
        console.error("Projects API error:", error);

        if (isMounted) {
          setProjects([]);
          setHasError(true);
        }
      } finally {
        if (isMounted) {
          setIsLoading(false);
        }
      }
    };

    fetchProjects();

    return () => {
      isMounted = false;
    };
  }, []);

  return (
    <section
      id="projects"
      dir="rtl"
      className="relative bg-gradient-to-b from-background to-card py-28"
      ref={ref}
    >

              <div className="absolute inset-0 opacity-10">
        <img
          src={contactImage}
          alt="City skyline"
          className="h-full w-full object-cover"
        />
      </div>
      {/* Animated Background */}
      <div className="absolute inset-0 opacity-10">
        <motion.div
          className="h-full w-full"
          style={{
            backgroundImage:
              "radial-gradient(circle at 50% 50%, var(--brand-primary) 1px, transparent 1px)",
            backgroundSize: "40px 40px",
          }}
          animate={{
            backgroundPosition: ["0px 0px", "40px 40px"],
          }}
          transition={{
            duration: 20,
            repeat: Infinity,
            ease: "linear",
          }}
        />
      </div>

      <div className="relative z-10 mx-auto max-w-7xl px-6">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8 }}
          className="mb-16 text-center"
        >
          <span className="mb-4 inline-block text-sm font-medium uppercase tracking-wider text-[var(--brand-primary)]">
            پروژه‌های یوتا
          </span>

          <h2
            className="mb-6 text-4xl font-medium text-foreground md:text-5xl"
            style={{ lineHeight: 1.35 }}
          >
            برخی از پروژه‌های موفق
            <span className="block text-[var(--brand-primary)]">
              گروه هوش مصنوعی یوتا
            </span>
          </h2>

          <p
            className="mx-auto max-w-3xl text-base text-muted-foreground md:text-lg"
            style={{ lineHeight: 1.9 }}
          >
            پروژه‌های موفق یوتا در توسعه کاتالیست، بهینه‌سازی فرآیند، صنعتی‌سازی تولید و تحلیل داده‌های صنعتی.
          </p>
        </motion.div>

        {isLoading ? (
          <div className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-10 text-center text-muted-foreground backdrop-blur-sm">
            در حال بارگذاری پروژه‌ها...
          </div>
        ) : projects.length === 0 ? (
          <div className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/70 p-10 text-center text-muted-foreground backdrop-blur-sm">
            {hasError
                    ? "خطا در دریافت پروژه‌ها از سرور"
                    : "هنوز پروژه‌ای برای نمایش وجود ندارد"}
          </div>
        ) : (
          /* Projects Grid */
          <div className="grid grid-cols-1 gap-8 md:grid-cols-2 lg:grid-cols-3">
            {projects.map((project, index) => (
              <motion.div
                key={project.slug}
                initial={{ opacity: 0, y: 50 }}
                animate={isInView ? { opacity: 1, y: 0 } : {}}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                onMouseEnter={() => setHoveredIndex(index)}
                onMouseLeave={() => setHoveredIndex(null)}
                className="group relative overflow-hidden rounded-2xl bg-card"
              >
                <Link
                  to={`/projects/${project.slug}`}
                  className="block focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary)]"
                  aria-label={`مشاهده جزئیات ${project.title}`}
                >
                  {/* Image Container */}
                  <div className="relative h-96 overflow-hidden">
                    <motion.img
                      src={getProjectImage(project)}
                      alt={project.cover_image?.alt_text || project.title}
                      className="h-full w-full object-cover"
                      animate={{
                        scale: hoveredIndex === index ? 1.1 : 1,
                      }}
                      transition={{ duration: 0.6 }}
                    />

                    {/* Gradient Overlay */}
                    <div className="absolute inset-0 bg-gradient-to-t from-card via-card/50 to-transparent" />

                    {/* Hover Glow Effect */}
                    <motion.div
                      className="absolute inset-0 bg-gradient-to-t from-[var(--brand-primary-soft)] to-transparent"
                      animate={{
                        opacity: hoveredIndex === index ? 1 : 0,
                      }}
                      transition={{ duration: 0.3 }}
                    />

                    {/* Secondary Glow */}
                    <motion.div
                      className="absolute inset-0 bg-[radial-gradient(circle_at_20%_20%,var(--brand-secondary-soft),transparent_36%)]"
                      animate={{
                        opacity: hoveredIndex === index ? 1 : 0,
                      }}
                      transition={{ duration: 0.3 }}
                    />

                    {/* Category Badge */}
                    <div className="absolute right-4 top-4">
                      <div className="rounded-full border border-[var(--brand-primary-border)] bg-background/80 px-4 py-2 backdrop-blur-sm">
                        <span className="text-xs font-medium text-[var(--brand-primary)]">
                          {project.client_name || "پروژه یوتا"}
                        </span>
                      </div>
                    </div>
                  </div>

                  {/* Content */}
                  <div className="relative p-6 text-right">
                    <h3 className="mb-2 text-xl font-medium text-foreground md:text-2xl">
                      {project.title}
                    </h3>

                    <p className="mb-3 text-sm text-muted-foreground">
                      {project.location || project.description}
                    </p>

                    <p className="mb-4 text-sm text-[var(--brand-primary)]">
                      {formatProjectDate(project.completion_date)}
                    </p>

                    {/* Learn More Button */}
                    <motion.div
                      className="group/btn flex items-center gap-2 text-sm font-medium text-foreground"
                      animate={{
                        x: hoveredIndex === index ? -5 : 0,
                      }}
                      transition={{ duration: 0.3 }}
                    >
                      توضیحات بیشتر
                      <ArrowLeft className="h-4 w-4 text-[var(--brand-primary)]" />
                    </motion.div>

                    {/* Brand Border on Hover */}
                    <motion.div
                      className="absolute bottom-0 right-0 h-1 bg-gradient-to-l from-[var(--brand-primary)] to-[var(--brand-secondary)]"
                      animate={{
                        width: hoveredIndex === index ? "100%" : "0%",
                      }}
                      transition={{ duration: 0.4 }}
                    />
                  </div>

                  {/* 3D Tilt Border */}
                  <div className="absolute -bottom-2 -right-2 h-16 w-16 rounded-tl-2xl border-b-2 border-r-2 border-[var(--brand-primary-border)] opacity-0 transition-opacity duration-300 group-hover:opacity-100" />
                </Link>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </section>
  );
}
