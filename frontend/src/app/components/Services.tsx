import { motion, useInView } from "motion/react";
import { useEffect, useRef, useState } from "react";
import type { CSSProperties, MouseEvent } from "react";
import {
  AlertTriangle,
  BellRing,
  Bot,
  BrainCircuit,
  Cpu,
  DatabaseZap,
  Eye,
  Layers,
  LineChart,
  Network,
  Sparkles,
  TimerReset,
  Wrench,
} from "lucide-react";
import type { LucideIcon } from "lucide-react";
import servicesImage from "../../assets/services.jpg";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const SERVICES_API_URL = `${API_BASE_URL}/cms/services`;

type MediaAsset = {
  id: string;
  file_url: string;
  alt_text?: string | null;
};

type ServiceFeature = {
  title: string;
  description: string;
  display_icon?: string | null;
};

type ServiceItem = {
  id: string;
  name: string;
  slug: string;
  summary: string;
  description: string;
  icon_identifier?: string | null;
  features?: ServiceFeature[];
  content_blocks?: Record<string, unknown>[];
  seo_metadata?: Record<string, unknown>;
  is_active?: boolean;
  sort_order?: number | boolean;
  cover_image_id?: string | null;
  cover_image?: MediaAsset | null;
  created_at?: string;
  updated_at?: string;
};

type Particle = {
  id: number;
  x: number;
  y: number;
  dx: number;
  dy: number;
  size: number;
};

const iconMap: Record<string, LucideIcon> = {
  bot: Bot,
  "brain-circuit": BrainCircuit,
  brain: BrainCircuit,
  cpu: Cpu,
  "database-zap": DatabaseZap,
  database: DatabaseZap,
  layers: Layers,
  network: Network,
  sparkles: Sparkles,
  wrench: Wrench,
  "alert-triangle": AlertTriangle,
  "bell-ring": BellRing,
  "timer-reset": TimerReset,
  "line-chart": LineChart,
  chart: LineChart,
  eye: Eye,
};

const starPositions = [
  { left: "14%", top: "18%", delay: "0s" },
  { left: "76%", top: "20%", delay: "0.35s" },
  { left: "86%", top: "58%", delay: "0.7s" },
  { left: "28%", top: "78%", delay: "1.05s" },
  { left: "56%", top: "34%", delay: "1.4s" },
];

function getServiceIcon(iconIdentifier?: string | null) {
  if (!iconIdentifier) return Sparkles;

  const normalized = iconIdentifier.trim().toLowerCase();

  return iconMap[normalized] || Sparkles;
}

function getServiceImageUrl(service: ServiceItem) {
  const fileUrl = service.cover_image?.file_url;

  if (!fileUrl) return null;

  if (fileUrl.startsWith("http://") || fileUrl.startsWith("https://")) {
    return fileUrl;
  }

  return `${API_BASE_URL}${fileUrl.startsWith("/") ? "" : "/"}${fileUrl}`;
}

function getSortOrder(service: ServiceItem) {
  if (typeof service.sort_order === "number") return service.sort_order;

  // Keeps the frontend safe if old DB rows still return boolean sort_order.
  if (typeof service.sort_order === "boolean") return service.sort_order ? 1 : 0;

  return 0;
}

export function Services() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });

  const [services, setServices] = useState<ServiceItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [hasError, setHasError] = useState(false);
  const [particles, setParticles] = useState<Record<number, Particle[]>>({});

  useEffect(() => {
    let isMounted = true;

    async function loadServices() {
      try {
        setIsLoading(true);
        setHasError(false);

        const response = await fetch(SERVICES_API_URL, {
          headers: {
            Accept: "application/json",
          },
        });

        if (!response.ok) {
          throw new Error(`Services API failed with status ${response.status}`);
        }

        const data: ServiceItem[] = await response.json();

        if (!isMounted) return;

        const activeServices = Array.isArray(data)
          ? data.filter((service) => service.is_active !== false)
          : [];

        const sortedServices = [...activeServices].sort(
          (a, b) => getSortOrder(a) - getSortOrder(b),
        );

        setServices(sortedServices);
      } catch (error) {
        console.error("Services API error:", error);

        if (!isMounted) return;

        setHasError(true);
        setServices([]);
      } finally {
        if (isMounted) {
          setIsLoading(false);
        }
      }
    }

    loadServices();

    return () => {
      isMounted = false;
    };
  }, []);

  const handleCardMouseMove = (event: MouseEvent<HTMLDivElement>) => {
    const rect = event.currentTarget.getBoundingClientRect();

    event.currentTarget.style.setProperty(
      "--mouse-x",
      `${event.clientX - rect.left}px`,
    );

    event.currentTarget.style.setProperty(
      "--mouse-y",
      `${event.clientY - rect.top}px`,
    );
  };

  const handleCardClick = (event: MouseEvent<HTMLDivElement>, index: number) => {
    const rect = event.currentTarget.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;

    const nextParticles = Array.from({ length: 12 }, (_, particleIndex) => {
      const angle = (Math.PI * 2 * particleIndex) / 12;
      const distance = 28 + (particleIndex % 4) * 7;

      return {
        id: Date.now() + particleIndex,
        x,
        y,
        dx: Math.cos(angle) * distance,
        dy: Math.sin(angle) * distance,
        size: 3 + (particleIndex % 3),
      };
    });

    setParticles((current) => ({ ...current, [index]: nextParticles }));

    window.setTimeout(() => {
      setParticles((current) => ({ ...current, [index]: [] }));
    }, 650);
  };

  return (
    <section
      id="services"
      dir="rtl"
      className="relative bg-background py-28"
      ref={ref}
    >
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute left-1/4 top-1/4 h-80 w-80 rounded-full bg-[var(--brand-secondary-soft)] blur-[100px]" />
        <div className="absolute bottom-1/4 right-1/4 h-80 w-80 rounded-full bg-[var(--brand-primary-soft)] blur-[100px]" />
      </div>

      <div className="relative z-10 mx-auto max-w-7xl px-6">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8 }}
          className="mb-14 text-center"
        >
          <span className="mb-4 inline-block text-sm font-medium uppercase tracking-wider text-[var(--brand-primary)]">
            خدمات یوتا
          </span>

          <h2
            className="mb-6 text-4xl font-semibold text-foreground md:text-5xl"
            style={{ lineHeight: 1.35 }}
          >
            اصلی‌ترین خدمات
            <span className="block text-[var(--brand-primary)]">
              گروه هوش مصنوعی یوتا
            </span>
          </h2>

          <p
            className="mx-auto max-w-3xl text-base text-muted-foreground md:text-lg"
            style={{ lineHeight: 1.9 }}
          >
            گروه هوش مصنوعی یوتا، با کمک ابزار هوش مصنوعی، داده‌های هر صنعت را
            در راستای رفع چالش‌های همان صنعت به‌کار می‌گیرد.
          </p>

          {isLoading && (
            <p className="mt-4 text-sm text-muted-foreground">
              در حال دریافت خدمات...
            </p>
          )}

          {hasError && (
            <p className="mt-4 text-sm text-[var(--brand-primary)]">
              دریافت خدمات از API با خطا مواجه شد.
            </p>
          )}
        </motion.div>

        <div className="flex flex-col gap-8 lg:flex-row lg:items-stretch">
          <div className="lg:min-w-0 lg:flex-[1.6]">
            {services.length > 0 ? (
              <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-2">
                {services.map((service, index) => {
                  const Icon = getServiceIcon(service.icon_identifier);
                  const imageUrl = getServiceImageUrl(service);

                  return (
                    <motion.div
                      key={service.id || service.slug}
                      initial={{ opacity: 0, y: 24 }}
                      animate={isInView ? { opacity: 1, y: 0 } : {}}
                      transition={{ duration: 0.55, delay: index * 0.08 }}
                      onMouseMove={handleCardMouseMove}
                      onClick={(event) => handleCardClick(event, index)}
                      style={
                        {
                          "--mouse-x": "50%",
                          "--mouse-y": "50%",
                          "--magic-glow": "132, 0, 255",
                        } as CSSProperties
                      }
                      className="group relative min-h-[255px] overflow-hidden rounded-2xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-secondary/30 to-card/30 p-5 backdrop-blur-sm transition-all duration-500 hover:border-[var(--brand-primary-border-strong)]"
                    >
                      {imageUrl && (
                        <div
                          className="absolute inset-0 z-0 bg-cover bg-center opacity-10 transition-opacity duration-500 group-hover:opacity-20"
                          style={{ backgroundImage: `url(${imageUrl})` }}
                        />
                      )}

                      <div className="pointer-events-none absolute inset-0 z-0 opacity-0 transition-opacity duration-500 group-hover:opacity-100">
                        <div className="absolute inset-0 bg-[radial-gradient(400px_circle_at_var(--mouse-x)_var(--mouse-y),rgba(var(--magic-glow),0.22),transparent_42%)]" />
                      </div>

                      <div className="pointer-events-none absolute inset-0 rounded-2xl opacity-0 transition-opacity duration-500 group-hover:opacity-100">
                        <div className="absolute inset-0 rounded-2xl bg-[radial-gradient(360px_circle_at_var(--mouse-x)_var(--mouse-y),rgba(var(--magic-glow),0.45),transparent_38%)]" />
                        <div className="absolute inset-[1px] rounded-[calc(1rem-1px)] bg-gradient-to-br from-secondary/30 to-card/30" />
                      </div>

                      {starPositions.map((star, starIndex) => (
                        <span
                          key={starIndex}
                          className="pointer-events-none absolute z-10 h-1.5 w-1.5 rounded-full bg-[var(--brand-primary-light)] opacity-0 transition-opacity duration-500 group-hover:animate-pulse group-hover:opacity-80"
                          style={{
                            left: star.left,
                            top: star.top,
                            animationDelay: star.delay,
                          }}
                        />
                      ))}

                      {(particles[index] || []).map((particle) => (
                        <motion.span
                          key={particle.id}
                          className="pointer-events-none absolute z-20 rounded-full bg-[var(--brand-primary)]"
                          initial={{
                            x: particle.x,
                            y: particle.y,
                            opacity: 1,
                            scale: 1,
                          }}
                          animate={{
                            x: particle.x + particle.dx,
                            y: particle.y + particle.dy,
                            opacity: 0,
                            scale: 0.25,
                          }}
                          transition={{ duration: 0.65, ease: "easeOut" }}
                          style={{ width: particle.size, height: particle.size }}
                        />
                      ))}

                      <div className="relative z-10 mb-4 inline-flex items-center justify-center rounded-xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-[var(--brand-primary-soft)] to-transparent p-3 transition-all duration-500 group-hover:border-[var(--brand-primary)]">
                        <Icon className="h-6 w-6 text-[var(--brand-primary)] transition-transform duration-500 group-hover:scale-110" />
                      </div>

                      <h3 className="relative z-10 mb-3 text-base font-semibold text-foreground transition-colors duration-300 group-hover:text-[var(--brand-primary)] md:text-lg">
                        {service.name}
                      </h3>

                      <p
                        className="relative z-10 text-xs text-muted-foreground transition-colors duration-300 group-hover:text-foreground/80 md:text-sm"
                        style={{ lineHeight: 1.85 }}
                      >
                        {service.summary || service.description}
                      </p>

                      {service.features && service.features.length > 0 && (
                        <div className="relative z-10 mt-4 flex flex-wrap gap-2">
                          {service.features.slice(0, 3).map((feature) => {
                            const FeatureIcon = getServiceIcon(feature.display_icon);

                            return (
                              <span
                                key={feature.title}
                                className="inline-flex items-center gap-1.5 rounded-full border border-[var(--brand-primary-border)] bg-background/40 px-3 py-1 text-[11px] text-muted-foreground"
                              >
                                <FeatureIcon className="h-3 w-3 text-[var(--brand-primary)]" />
                                {feature.title}
                              </span>
                            );
                          })}
                        </div>
                      )}

                      {/* <Link
                        to={`/services/${service.slug}`}
                        className="relative z-10 mt-5 inline-flex text-xs font-medium text-[var(--brand-primary)] transition-colors hover:text-[var(--brand-primary-light)]"
                        onClick={(event) => event.stopPropagation()}
                      >
                        مشاهده جزئیات
                      </Link> */}

                      <motion.div
                        className="absolute bottom-0 left-0 z-10 h-1 bg-gradient-to-r from-[var(--brand-primary)] via-[var(--brand-primary-light)] to-[var(--brand-secondary)]"
                        initial={{ width: "0%" }}
                        whileInView={{ width: "100%" }}
                        transition={{ duration: 0.8, delay: index * 0.08 }}
                        viewport={{ once: true }}
                      />
                    </motion.div>
                  );
                })}
              </div>
            ) : (
              !isLoading && (
                <div className="rounded-2xl border border-[var(--brand-primary-border)] bg-card/30 p-8 text-center text-muted-foreground">
                  هیچ خدمتی برای نمایش از API دریافت نشد.
                </div>
              )
            )}
          </div>

          <motion.div
            initial={{ opacity: 0, x: -28 }}
            animate={isInView ? { opacity: 1, x: 0 } : {}}
            transition={{ duration: 0.8, delay: 0.18 }}
            className="relative min-h-[420px] overflow-hidden rounded-[2rem] lg:flex-[0.72]"
          >
            <img
              src={servicesImage}
              alt="خدمات هوش مصنوعی یوتا"
              className="h-full min-h-[420px] w-full object-cover"
              loading="lazy"
            />
          </motion.div>
        </div>

        {/* <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8, delay: 0.5 }}
          className="mt-16 text-center"
        >
          <Link to="/services">
            <button className="group relative overflow-hidden rounded-lg border-2 border-[var(--brand-primary)] bg-transparent px-12 py-4 backdrop-blur-sm transition-all duration-300 hover:border-[var(--brand-primary-light)] hover:bg-[var(--brand-primary-soft)] hover:shadow-[0_0_30px_var(--brand-glow)]">
              <span className="relative z-10 font-medium text-[var(--brand-primary)]">
                مشاهده همه خدمات
              </span>
            </button>
          </Link>
        </motion.div> */}
      </div>
    </section>
  );
}
