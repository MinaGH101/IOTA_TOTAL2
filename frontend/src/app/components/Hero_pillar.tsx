import { motion } from "motion/react";
import { ChevronDown } from "lucide-react";
import heroImage from "../../assets/bg.jpg";
import LightRays from "./ui/LightRays";
import LightPillar from "./ui/LightPillar";

export function Hero() {
  return (
    <section
      id="home"
      className="relative min-h-screen w-full overflow-hidden bg-background"
    >
      {/* Background Image with Overlay */}
      <div className="absolute inset-0">
        <img
          src={heroImage}
          alt="Futuristic city architecture"
          className="h-full w-full object-cover opacity-45 light-theme:opacity-25"
        />

        <div className="absolute inset-0 bg-gradient-to-b from-background/92 via-background/78 to-background" />
      </div>

      {/* Light Rays Effect */}
      {/* <div className="pointer-events-none absolute inset-0 z-[1] h-full w-full">
        <LightRays
          raysOrigin="top-center"
          raysColor="#e0ace0"
          raysSpeed={1}
          lightSpread={0.5}
          rayLength={3}
          followMouse={true}
          mouseInfluence={0.1}
          noiseAmount={0}
          distortion={0}
          className="custom-rays"
          pulsating={false}
          fadeDistance={1}
          saturation={1}
        />
      </div> */}

      {/* Light Pillar Effect */}
      <div className="pointer-events-none absolute inset-0 z-[2] h-full w-full">
        <LightPillar
          topColor="#5227FF"
          bottomColor="#FF9FFC"
          intensity={1}
          rotationSpeed={0.8}
          glowAmount={0.0015}
          pillarWidth={3}
          pillarHeight={0.4}
          noiseIntensity={0.5}
          pillarRotation={35}
          interactive={false}
          mixBlendMode="screen"
          quality="high"
        />
      </div>

      {/* Animated Particles */}
      <div className="pointer-events-none absolute inset-0 overflow-hidden">
        {[...Array(26)].map((_, index) => (
          <motion.div
            key={index}
            className="absolute h-1 w-1 rounded-full bg-[var(--brand-primary)]"
            style={{
              right: `${Math.random() * 100}%`,
              top: `${Math.random() * 100}%`,
            }}
            animate={{
              y: [0, -100, 0],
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

      {/* Turquoise Light Streaks */}
      <div className="absolute inset-0">
        <motion.div
          className="absolute left-0 top-1/4 h-[2px] w-full bg-gradient-to-r from-transparent via-[var(--brand-primary)]/50 to-transparent"
          animate={{
            x: ["-100%", "100%"],
            opacity: [0, 1, 0],
          }}
          transition={{
            duration: 4,
            repeat: Infinity,
            repeatDelay: 3,
          }}
        />

        <motion.div
          className="absolute left-0 top-3/4 h-[2px] w-full bg-gradient-to-r from-transparent via-[var(--brand-primary)]/45 to-transparent"
          animate={{
            x: ["100%", "-100%"],
            opacity: [0, 1, 0],
          }}
          transition={{
            duration: 5,
            repeat: Infinity,
            repeatDelay: 2,
          }}
        />
      </div>

      {/* Content */}
      <div className="relative z-10 flex min-h-screen flex-col justify-center px-6 pb-20 pt-28 md:px-10 md:pb-0 md:pt-20">
        <div
          className="mx-auto grid w-full max-w-7xl grid-cols-1 items-center gap-10 md:grid-cols-[1fr_0.55fr_1fr] md:gap-8"
          dir="ltr"
        >
          {/* English Text - Left Side */}
          <motion.div
            initial={{ opacity: 0, x: -34 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 1, delay: 0.32 }}
            className="order-3 text-center md:order-1 md:text-left"
            dir="ltr"
          >

            <h1 className="mb-4 text-5xl font-semibold leading-[1.1] tracking-tight text-foreground sm:text-6xl md:text-7xl lg:text-8xl">
  IOTA
</h1>
            <h1 className="mb-4 text-3xl font-bold leading-[1.2] tracking-tight text-foreground sm:text-4xl md:text-5xl lg:text-6xl">
              TECHNOLOGY
            </h1>

            <p className="mb-7 text-sm font-normal leading-7 text-muted-foreground sm:text-base md:text-lg lg:text-xl">
              The intelligent pulse of your business
            </p>

            <a href="#projects" className="inline-flex">
              <button className="group relative overflow-hidden rounded-lg border-2 border-[var(--brand-primary-border-strong)] bg-transparent px-7 py-3 backdrop-blur-sm transition-all duration-300 hover:border-[var(--brand-primary)] hover:bg-[var(--brand-primary-soft)] sm:px-8 sm:py-3.5 md:px-10 md:py-4">
                <span className="relative z-10 text-sm font-semibold text-[var(--brand-primary)] md:text-base">
                  View Software Demo
                </span>
              </button>
            </a>
          </motion.div>

          {/* Space for LightPillar - Middle */}
          <div className="order-2 pointer-events-none flex min-h-[160px] items-center justify-center md:min-h-[520px]" />

          {/* Persian Text - Right Side */}
          <motion.div
            initial={{ opacity: 0, x: 34 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 1, delay: 0.32 }}
            className="order-1 text-center md:order-3 md:text-right"
            dir="rtl"
          >
            <h1 className="mb-4 text-3xl font-semibold leading-[1.35] tracking-tight text-foreground sm:text-4xl md:text-5xl lg:text-6xl">
              گروه هوش مصنوعی یوتا
            </h1>

            <p className="mb-7 text-sm font-normal leading-7 text-muted-foreground sm:text-base md:text-lg lg:text-xl">
              تپش هوشمند کسب و کار شما
            </p>

            <a href="#projects" className="inline-flex">
              <button className="group relative overflow-hidden rounded-lg border-2 border-[var(--brand-primary)] bg-[var(--brand-primary)] px-7 py-3 transition-all duration-300 hover:bg-[var(--brand-primary-light)] sm:px-8 sm:py-3.5 md:px-10 md:py-4">
                <span className="relative z-10 text-sm font-semibold text-[#0a0e1a] md:text-base">
                  مشاهده دموی نرم افزار
                </span>
              </button>
            </a>
          </motion.div>
        </div>

        {/* Scroll Indicator */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1, y: [0, 10, 0] }}
          transition={{
            opacity: { duration: 1, delay: 1.4 },
            y: { duration: 2, repeat: Infinity },
          }}
          className="absolute bottom-8 left-1/2 -translate-x-1/2 md:bottom-12"
        >
          <ChevronDown className="h-8 w-8 text-[var(--brand-primary)]" />
        </motion.div>
      </div>

      {/* Floating Geometric Lines */}
      <div className="absolute inset-0 overflow-hidden opacity-20">
        <motion.div
          className="absolute left-1/4 top-1/3 h-40 w-40 border border-[var(--brand-primary)]"
          animate={{
            rotate: 360,
            scale: [1, 1.1, 1],
          }}
          transition={{
            duration: 20,
            repeat: Infinity,
          }}
        />

        <motion.div
          className="absolute right-1/4 top-2/3 h-32 w-32 border border-[var(--brand-secondary)]"
          animate={{
            rotate: -360,
            scale: [1, 0.9, 1],
          }}
          transition={{
            duration: 15,
            repeat: Infinity,
          }}
        />
      </div>
    </section>
  );
}