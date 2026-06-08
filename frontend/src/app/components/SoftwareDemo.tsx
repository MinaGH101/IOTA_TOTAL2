import { motion } from "motion/react";
import {
  ArrowLeft,
  Bot,
  BrainCircuit,
  CalendarCheck,
  CheckCircle2,
  ChevronLeft,
  LineChart,
  MessageSquareText,
  Play,
  ShieldCheck,
  Sparkles,
  Workflow,
  Zap,
} from "lucide-react";
import Orb from "./ui/Orb";
import SideRays from "./ui/SideRays";

const demoHighlights = [
  {
    icon: BrainCircuit,
    title: "تحلیل هوشمند داده‌ها",
    text: "نمایش جریان تصمیم‌سازی، گزارش‌های مدیریتی و پیشنهادهای هوشمند برای تیم شما.",
  },
  {
    icon: Bot,
    title: "دستیار هوش مصنوعی سازمانی",
    text: "پاسخ‌گویی، جست‌وجوی اسناد، خلاصه‌سازی و انجام کارهای تکراری با یک تجربه ساده.",
  },
  {
    icon: Workflow,
    title: "اتوماسیون فرآیندها",
    text: "اتصال مرحله‌های کاری، کاهش خطاهای انسانی و سریع‌تر کردن عملیات روزانه کسب‌وکار.",
  },
];

const demoSteps = [
  "بررسی نیازهای کسب‌وکار شما",
  "نمایش سناریوهای واقعی روی محصول",
  "پیشنهاد مسیر پیاده‌سازی اختصاصی",
];

const useCases = [
  "اتوماسیون پشتیبانی مشتریان",
  "تحلیل فروش و رفتار کاربران",
  "داشبورد مدیریتی هوشمند",
  "جست‌وجو و خلاصه‌سازی اسناد سازمانی",
  "پیش‌بینی روندها و هشدارهای عملیاتی",
  "یکپارچه‌سازی با نرم‌افزارهای موجود",
];

export function SoftwareDemo() {
  return (
    <main className="relative min-h-screen overflow-hidden bg-black text-white">
      {/* Background */}
      <div className="absolute inset-0">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_20%,rgba(99,102,241,0.22),transparent_32%),linear-gradient(180deg,rgba(0,0,0,0.72),rgba(0,0,0,1))]" />
        <div className="absolute inset-x-0 top-0 h-[780px] opacity-90">
          <SideRays
            speed={2.0}
            rayColor1="rgb(202, 2, 175)"
            rayColor2="#005eff"
            intensity={1.7}
            spread={0.35}
            origin="top-right"
            tilt={0}
            saturation={1.25}
            blend={0.72}
            falloff={2.0}
            opacity={0.72}
          />
        </div>
      </div>

      <div className="pointer-events-none absolute inset-0 z-[1] overflow-hidden">
        {[...Array(28)].map((_, index) => (
          <motion.div
            key={index}
            className="absolute h-1 w-1 rounded-full bg-[var(--brand-primary)]"
            style={{
              right: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
            }}
            animate={{
              y: [0, -110, 0],
              opacity: [0, 1, 0],
            }}
            transition={{
              duration: 3 + Math.random() * 4,
              repeat: Infinity,
              delay: Math.random() * 2,
            }}
          />
        ))}
      </div>

      {/* Hero */}
      <section className="relative z-10 px-6 pb-20 pt-32 md:px-10 md:pb-28 md:pt-36" dir="rtl">
        <div className="mx-auto grid w-full max-w-7xl items-center gap-12 lg:grid-cols-[1.05fr_0.95fr]">
          <motion.div
            initial={{ opacity: 0, y: 32 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="text-center lg:text-right"
          >
            <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-white/5 px-4 py-2 text-sm text-white/75 backdrop-blur-md">
              <Sparkles className="h-4 w-4 text-[var(--brand-primary)]" />
              تجربه زنده راهکارهای هوش مصنوعی یوتا
            </div>

            <h1 className="mx-auto max-w-4xl text-4xl font-semibold leading-[1.25] tracking-tight sm:text-5xl md:text-6xl lg:mx-0 lg:text-7xl">
              دموی نرم‌افزار هوش مصنوعی برای کسب‌وکار شما
            </h1>

            <p className="mx-auto mt-6 max-w-2xl text-base leading-8 text-white/68 sm:text-lg md:text-xl lg:mx-0">
              در این صفحه می‌توانید با تجربه نرم‌افزاری یوتا، سناریوهای کاربردی، امکانات اصلی و مسیر دریافت دمو آشنا شوید. تمرکز ما روی ساخت ابزارهای هوشمند، قابل استفاده و مناسب نیاز واقعی شرکت‌هاست.
            </p>

            <div className="mt-8 flex flex-col items-center justify-center gap-4 sm:flex-row lg:justify-start">
              <a
                href="#request-demo"
                className="group inline-flex items-center gap-2 rounded-xl bg-[var(--brand-primary)] px-7 py-3.5 text-sm font-semibold text-black transition-all duration-300 hover:scale-105 hover:bg-[var(--brand-primary-light)] sm:text-base"
              >
                درخواست مشاهده دمو
                <ChevronLeft className="h-5 w-5 transition-transform duration-300 group-hover:-translate-x-1" />
              </a>

              <a
                href="/#contact"
                className="inline-flex items-center gap-2 rounded-xl border border-white/15 bg-white/5 px-7 py-3.5 text-sm font-semibold text-white backdrop-blur-md transition-all duration-300 hover:border-[var(--brand-primary)] hover:text-[var(--brand-primary)] sm:text-base"
              >
                مشاوره با تیم یوتا
                <ArrowLeft className="h-4 w-4" />
              </a>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, scale: 0.94 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.9, delay: 0.15 }}
            className="relative mx-auto h-[360px] w-full max-w-[560px] sm:h-[460px] lg:h-[560px]"
          >
            <div className="absolute inset-0 rounded-[2rem] border border-white/10 bg-white/[0.03] shadow-2xl shadow-[var(--brand-primary)]/10 backdrop-blur-sm" />
            <div className="absolute inset-0 overflow-hidden rounded-[2rem]">
              <Orb
                hoverIntensity={0.6}
                rotateOnHover
                hue={315}
                forceHoverState={false}
                backgroundColor="#000000"
              />
            </div>
            <div className="absolute inset-x-5 bottom-5 rounded-2xl border border-white/10 bg-black/55 p-5 text-right backdrop-blur-xl">
              <div className="mb-3 flex items-center justify-between gap-3">
                <span className="rounded-full bg-[var(--brand-primary)]/15 px-3 py-1 text-xs font-semibold text-[var(--brand-primary)]">
                  Live AI Demo
                </span>
                <Play className="h-5 w-5 text-[var(--brand-primary)]" />
              </div>
              <p className="text-lg font-semibold text-white">داشبورد هوشمند + دستیار سازمانی</p>
              <p className="mt-2 text-sm leading-6 text-white/62">
                یک تجربه نمایشی برای دیدن تحلیل‌ها، اتوماسیون‌ها و پاسخ‌های هوشمند در کنار هم.
              </p>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Highlights */}
      <section className="relative z-10 px-6 py-12 md:px-10" dir="rtl">
        <div className="mx-auto max-w-7xl">
          <div className="grid gap-5 md:grid-cols-3">
            {demoHighlights.map((item, index) => {
              const Icon = item.icon;
              return (
                <motion.div
                  key={item.title}
                  initial={{ opacity: 0, y: 28 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true, amount: 0.25 }}
                  transition={{ duration: 0.6, delay: index * 0.08 }}
                  className="rounded-3xl border border-white/10 bg-white/[0.045] p-6 text-right backdrop-blur-xl transition-all duration-300 hover:-translate-y-1 hover:border-[var(--brand-primary)]/60 hover:bg-white/[0.07]"
                >
                  <div className="mb-5 flex h-12 w-12 items-center justify-center rounded-2xl bg-[var(--brand-primary)]/15 text-[var(--brand-primary)]">
                    <Icon className="h-6 w-6" />
                  </div>
                  <h2 className="text-xl font-semibold text-white">{item.title}</h2>
                  <p className="mt-3 text-sm leading-7 text-white/62">{item.text}</p>
                </motion.div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Demo Experience */}
      <section className="relative z-10 px-6 py-16 md:px-10 md:py-24" dir="rtl">
        <div className="mx-auto grid max-w-7xl gap-8 lg:grid-cols-[0.9fr_1.1fr]">
          <motion.div
            initial={{ opacity: 0, x: 32 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true, amount: 0.25 }}
            transition={{ duration: 0.7 }}
            className="rounded-[2rem] border border-white/10 bg-white/[0.04] p-6 backdrop-blur-xl md:p-8"
          >
            <div className="mb-6 flex items-center gap-3">
              <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-[var(--brand-primary)]/15 text-[var(--brand-primary)]">
                <MessageSquareText className="h-6 w-6" />
              </div>
              <div>
                <p className="text-sm text-white/55">سناریوی پیشنهادی</p>
                <h2 className="text-2xl font-semibold text-white">دموی متناسب با نیاز شما</h2>
              </div>
            </div>

            <div className="space-y-4">
              {demoSteps.map((step, index) => (
                <div key={step} className="flex items-center gap-4 rounded-2xl border border-white/10 bg-black/30 p-4">
                  <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[var(--brand-primary)] text-sm font-bold text-black">
                    {index + 1}
                  </span>
                  <p className="text-sm font-medium leading-7 text-white/78">{step}</p>
                </div>
              ))}
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, x: -32 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true, amount: 0.25 }}
            transition={{ duration: 0.7, delay: 0.08 }}
            className="rounded-[2rem] border border-white/10 bg-gradient-to-br from-white/[0.07] to-white/[0.025] p-6 backdrop-blur-xl md:p-8"
          >
            <h2 className="text-3xl font-semibold leading-[1.35] text-white md:text-4xl">
              چه چیزهایی در دمو می‌بینید؟
            </h2>
            <p className="mt-4 text-base leading-8 text-white/62">
              هدف این صفحه فقط نمایش ظاهر محصول نیست؛ دمو باید نشان دهد هوش مصنوعی چطور در عملیات واقعی شرکت شما اثر می‌گذارد.
            </p>

            <div className="mt-8 grid gap-3 sm:grid-cols-2">
              {useCases.map((item) => (
                <div key={item} className="flex items-start gap-3 rounded-2xl border border-white/10 bg-black/25 p-4">
                  <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                  <span className="text-sm leading-7 text-white/75">{item}</span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>
      </section>

      {/* Metrics / Trust */}
      <section className="relative z-10 px-6 py-12 md:px-10" dir="rtl">
        <div className="mx-auto grid max-w-7xl gap-5 md:grid-cols-3">
          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 backdrop-blur-xl">
            <LineChart className="mb-5 h-8 w-8 text-[var(--brand-primary)]" />
            <p className="text-3xl font-semibold text-white">Insight</p>
            <p className="mt-2 text-sm leading-7 text-white/58">گزارش و تحلیل قابل فهم برای تصمیم‌گیری سریع‌تر</p>
          </div>
          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 backdrop-blur-xl">
            <Zap className="mb-5 h-8 w-8 text-[var(--brand-primary)]" />
            <p className="text-3xl font-semibold text-white">Automation</p>
            <p className="mt-2 text-sm leading-7 text-white/58">کاهش کارهای تکراری و افزایش سرعت تیم‌ها</p>
          </div>
          <div className="rounded-3xl border border-white/10 bg-white/[0.04] p-6 backdrop-blur-xl">
            <ShieldCheck className="mb-5 h-8 w-8 text-[var(--brand-primary)]" />
            <p className="text-3xl font-semibold text-white">Control</p>
            <p className="mt-2 text-sm leading-7 text-white/58">طراحی قابل تنظیم براساس ساختار و سطح دسترسی سازمان</p>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section id="request-demo" className="relative z-10 px-6 pb-24 pt-14 md:px-10 md:pb-32" dir="rtl">
        <div className="mx-auto max-w-5xl rounded-[2rem] border border-[var(--brand-primary)]/35 bg-[var(--brand-primary)]/10 p-7 text-center backdrop-blur-xl md:p-10">
          <CalendarCheck className="mx-auto mb-5 h-10 w-10 text-[var(--brand-primary)]" />
          <h2 className="text-3xl font-semibold leading-[1.35] text-white md:text-5xl">
            آماده مشاهده دمو هستید؟
          </h2>
          <p className="mx-auto mt-4 max-w-2xl text-base leading-8 text-white/65">
            برای شروع، از بخش تماس با ما پیام بگذارید تا تیم یوتا مناسب‌ترین سناریوی نمایشی را برای کسب‌وکار شما آماده کند.
          </p>
          <div className="mt-8 flex flex-col items-center justify-center gap-4 sm:flex-row">
            <a
              href="/#contact"
              className="rounded-xl bg-[var(--brand-primary)] px-8 py-3.5 text-sm font-semibold text-black transition-all duration-300 hover:scale-105 hover:bg-[var(--brand-primary-light)] sm:text-base"
            >
              ثبت درخواست دمو
            </a>
            <a
              href="/"
              className="rounded-xl border border-white/15 bg-white/5 px-8 py-3.5 text-sm font-semibold text-white transition-all duration-300 hover:border-[var(--brand-primary)] hover:text-[var(--brand-primary)] sm:text-base"
            >
              بازگشت به صفحه اصلی
            </a>
          </div>
        </div>
      </section>
    </main>
  );
}
