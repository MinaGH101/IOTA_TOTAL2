import { motion, useInView } from "motion/react";
import { useRef, useState } from "react";
import { Link } from "react-router";
import { ArrowLeft, MapPin, Sparkles } from "lucide-react";
import contactImage from "../../assets/sd.png";
import { projects } from "./projectData";

export function Projects() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const [hoveredIndex, setHoveredIndex] = useState<number | null>(null);

  return (
    <section
      id="projects"
      dir="rtl"
      className="relative overflow-hidden bg-gradient-to-b from-background to-card py-28"
      ref={ref}
    >
      {/* Background Image */}
      <div className="absolute inset-0 opacity-10">
        <img
          src={contactImage}
          alt="City skyline"
          className="h-full w-full object-cover"
        />
      </div>

      {/* Animated Background Dots */}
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

      {/* Soft Glow */}
      <div className="pointer-events-none absolute left-1/2 top-20 h-72 w-72 -translate-x-1/2 rounded-full bg-[var(--brand-primary)]/10 blur-3xl" />

      <div className="relative z-10 mx-auto max-w-7xl px-6">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8 }}
          className="mb-16 text-center"
        >
          <span className="mb-4 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-card/70 px-4 py-2 text-sm font-medium text-[var(--brand-primary)] backdrop-blur-sm">
            <Sparkles className="h-4 w-4" />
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
            پروژه‌های موفق یوتا در توسعه کاتالیست، بهینه‌سازی فرآیند،
            صنعتی‌سازی تولید و تحلیل داده‌های صنعتی.
          </p>
        </motion.div>

        {/* Projects Grid */}
        <div className="grid grid-cols-1 gap-8 md:grid-cols-2 lg:grid-cols-3">
          {projects.map((project, index) => (
            <motion.div
              key={project.slug}
              initial={{ opacity: 0, y: 50 }}
              animate={isInView ? { opacity: 1, y: 0 } : {}}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              onMouseEnter={() => setHoveredIndex(index)}
              onMouseLeave={() => setHoveredIndex(null)}
              className="group relative overflow-hidden rounded-2xl border border-[var(--brand-primary-border)] bg-card/80 shadow-lg shadow-black/10 backdrop-blur-sm"
            >
              <Link
                to={`/projects/${project.slug}`}
                className="block focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary)]"
                aria-label={`مشاهده جزئیات ${project.title}`}
              >
                {/* Image Container */}
                <div className="relative h-96 overflow-hidden">
                  <motion.img
                    src={project.image}
                    alt={project.title}
                    className="h-full w-full object-cover"
                    animate={{
                      scale: hoveredIndex === index ? 1.1 : 1,
                    }}
                    transition={{ duration: 0.6 }}
                  />

                  {/* Gradient Overlay */}
                  <div className="absolute inset-0 bg-gradient-to-t from-card via-card/55 to-transparent" />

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
                        {project.category}
                      </span>
                    </div>
                  </div>

                  {/* Stats Badge */}
                  <div className="absolute bottom-4 right-4 left-4">
                    <div className="rounded-2xl border border-white/10 bg-black/35 px-4 py-3 text-right backdrop-blur-md">
                      <span className="text-xs font-medium leading-6 text-white/85">
                        {project.stats}
                      </span>
                    </div>
                  </div>
                </div>

                {/* Content */}
                <div className="relative p-6 text-right">
                  <h3 className="mb-3 text-xl font-medium text-foreground md:text-2xl">
                    {project.title}
                  </h3>

                  <div className="mb-3 flex items-center gap-2 text-sm text-muted-foreground">
                    <MapPin className="h-4 w-4 shrink-0 text-[var(--brand-primary)]" />
                    <span>{project.location}</span>
                  </div>

                  <p
                    className="mb-5 text-sm text-muted-foreground"
                    style={{ lineHeight: 1.9 }}
                  >
                    {project.summary}
                  </p>

                  {/* Technologies */}
                  <div className="mb-5 flex flex-wrap gap-2">
                    {project.technologies.slice(0, 3).map((technology) => (
                      <span
                        key={technology}
                        className="rounded-full border border-[var(--brand-primary-border)] bg-[var(--brand-primary-soft)] px-3 py-1 text-xs text-[var(--brand-primary)]"
                      >
                        {technology}
                      </span>
                    ))}
                  </div>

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
      </div>
    </section>
  );
}