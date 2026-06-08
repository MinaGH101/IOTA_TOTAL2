import { motion } from "motion/react";
import { BrainCircuit, DatabaseZap, Network, ShieldCheck } from "lucide-react";
import MetaBalls from "./ui/MetaBalls";


const stats = [
  { value: "تجربه", label: "بیش از 7 پروژه موفق" },
  { value: "خلاقیت", label: "راهکار برای هر چالش" },
  { value: "تعهد", label: "نظم و دقت در تحویل" },
  { value: "پشتیبانی", label: "پشتیبانی همیشگی" },
];

const features = [
  {
    icon: BrainCircuit,
    title: "تجربه",
    text: "بیش از 7 پروژه موفق",
  },
  {
    icon: DatabaseZap,
    title: "خلاقیت",
    text: "راهکار برای هر چالش",
  },
  {
    icon: Network,
    title: "تعهد",
    text: "نظم و دقت در تحویل",
  },
  {
    icon: ShieldCheck,
    title: "پشتیبانی",
    text: "پشتیبانی همیشگی",
  },
];

export function About() {
  return (
    <section
      id="about"
      className="relative overflow-hidden bg-background py-28"
    >

      <div className="absolute inset-0 opacity-30">
        <div className="absolute right-1/4 top-10 h-96 w-96 rounded-full bg-[var(--brand-primary-soft)] blur-[120px]" />
        <div className="absolute bottom-0 left-1/4 h-96 w-96 rounded-full bg-[var(--brand-secondary-soft)] blur-[120px]" />
      </div>

      <div className="relative z-10 mx-auto grid w-full max-w-7xl grid-cols-1 gap-14 px-6 lg:grid-cols-2">
        {/* Visual */}
        <motion.div
          initial={{ opacity: 0, x: 45 }}
          whileInView={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.8 }}
          viewport={{ once: true }}
          className="relative min-h-[500px] overflow-hidden rounded-[2rem] border border-[var(--brand-primary-border)] bg-gradient-to-br from-card via-secondary to-background shadow-[0_0_90px_rgba(0,0,0,0.28)]"
        >
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_35%_25%,var(--brand-primary-soft),transparent_28%),radial-gradient(circle_at_75%_70%,var(--brand-secondary-soft),transparent_32%)]" />

          <MetaBalls
            color="#ffffff"
            cursorBallColor="#ffffff"
            cursorBallSize={2}
            ballCount={15}
            animationSize={30}
            enableMouseInteraction
            enableTransparency={true}
            hoverSmoothness={0.15}
            clumpFactor={1}
            speed={0.3}
          />

          <div className="absolute inset-0 bg-gradient-to-br from-transparent via-transparent to-background/35" />

          <div className="absolute bottom-8 right-8 rounded-2xl border border-[var(--brand-primary-border)] bg-background/70 p-5 backdrop-blur-xl light-theme:bg-white/80">
            <div className="text-xl font-semibold text-foreground">
              iota Lab
            </div>
            <div className="text-sm font-normal text-[var(--brand-primary)]">
              AI Engineering Studio
            </div>
          </div>
        </motion.div>

        {/* Content */}
        <div className="flex flex-col justify-center">
          <motion.span
            initial={{ opacity: 0, y: 18 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.65 }}
            viewport={{ once: true }}
            className="mb-4 text-sm font-semibold text-[var(--brand-primary)]"
          >
            با یوتا در زمان سفر کنید
          </motion.span>

          <motion.h2
            initial={{ opacity: 0, y: 22 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.75 }}
            viewport={{ once: true }}
            className="text-3xl font-semibold leading-[1.55] text-foreground md:text-5xl"
          >
            فناوری یوتا
            <span className="block text-[var(--brand-primary)]">
              هوش مصنوعی در صنعت
            </span>
          </motion.h2>

          <motion.p
            initial={{ opacity: 0, y: 22 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.75, delay: 0.12 }}
            viewport={{ once: true }}
            className="mt-7 text-base font-normal leading-8 text-muted-foreground md:text-lg"
          >
            گروه هوش مصنوعی یوتا با هدف توسعه‌ و بکارگیری هوش مصنوعی در صنعت، از سال 1399 کار خود را آغاز کرد. این گروه که متشکل از متخصصان هوش مصنوعی، مهندسان مواد و متالورژی، شیمی و نرم‌افزار است، با هدف ارائه و پیاده‌سازی راهکار چالش‌های صنعتی به کمک ابزار هوش مصنوعی به فعالیت می‌پردازد.
          </motion.p>

          {/* <div className="mt-10 grid grid-cols-1 gap-5 sm:grid-cols-2">
            {stats.map((item, index) => (
              <motion.div
                key={item.label}
                initial={{ opacity: 0, y: 22 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.65, delay: index * 0.08 }}
                viewport={{ once: true }}
                className="rounded-2xl border border-[var(--brand-primary-border)] bg-white/[0.04] p-6 backdrop-blur transition-all duration-300 hover:border-[var(--brand-primary-border-strong)] hover:shadow-[0_0_35px_var(--brand-glow)] light-theme:bg-white/75"
              >
                <div className="text-2xl font-semibold text-foreground">
                  {item.value}
                </div>
                <div className="mt-2 text-sm font-normal text-muted-foreground">
                  {item.label}
                </div>
              </motion.div>
            ))}
          </div> */}
        </div>
      </div>

      <div className="relative z-10 mx-auto mt-20 grid w-full max-w-7xl grid-cols-1 gap-6 px-6 md:grid-cols-2 lg:grid-cols-4">
        {features.map((feature, index) => {
          const Icon = feature.icon;

          return (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 26 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.65, delay: index * 0.08 }}
              viewport={{ once: true }}
              className="rounded-[1.5rem] border border-[var(--brand-primary-border)] bg-white/[0.04] p-7 backdrop-blur transition-all duration-300 hover:-translate-y-2 hover:border-[var(--brand-primary-border-strong)] light-theme:bg-white/75"
            >
              <div className="mb-6 inline-flex rounded-2xl border border-[var(--brand-primary-border)] bg-[var(--brand-primary-soft)] p-4">
                <Icon className="h-7 w-7 text-[var(--brand-primary)]" />
              </div>

              <h3 className="text-lg font-semibold text-foreground">
                {feature.title}
              </h3>

              <p className="mt-4 text-sm font-normal leading-7 text-muted-foreground">
                {feature.text}
              </p>
            </motion.div>
          );
        })}
      </div>
    </section>
  );
}