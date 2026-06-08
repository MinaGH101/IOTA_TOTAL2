import { motion } from "motion/react";
import { ChevronDown } from "lucide-react";
import heroImage from "../../assets/bg.jpg";
import Orb from "./ui/Orb";
import SideRays from "./ui/SideRays";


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



      {/* Orb Effect */}
      <div className="absolute inset-0 z-[2] flex justify-center items-center pointer-events-none">
        <div style={{ width: "100%", height: "600px", position: "relative" }}>
          <Orb
            hoverIntensity={0.9}
            rotateOnHover
            hue={340}
            forceHoverState={false}
            backgroundColor="#00000000"
          />
        </div>
      </div>

      {/* Side Rays Effect */}
      <div className="absolute inset-0 z-[1] pointer-events-none">
        <div style={{ width: "100%", height: "935px", position: "relative" }}>
          <SideRays
            speed={2.0}
            rayColor1="rgb(202, 2, 175)"
            rayColor2="#005eff"
            intensity={0.8}
            spread={1.0}
            origin="top-right"
            tilt={0}
            saturation={1.0}
            blend={0.75}
            falloff={2.0}
            opacity={0.01}
          />
        </div>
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

      {/* Content */}
      <div className="relative z-10 flex min-h-screen flex-col justify-center px-6 pb-20 pt-28 md:px-10 md:pb-0 md:pt-20">
        <motion.div
          initial={{ opacity: 0, y: 34 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, delay: 0.32 }}
          className="mx-auto flex w-full max-w-3xl flex-col items-center justify-center text-center md:max-w-5xl"
        >
          {/* Farsi Title - Priority */}
          <p
            className="mb-3 text-4xl font-semibold leading-[1.2] text-white sm:text-5xl md:text-6xl lg:text-7xl"
            dir="rtl"
          >
            گروه هوش مصنوعی یوتا
          </p>

          <p
            className="mb-6 text-xl font-semibold leading-[1.5] text-white/80 sm:text-4xl md:text-5xl lg:text-3xl"
            dir="rtl"
          >
            تپش هوشمند کسب و کار شما
          </p>

          {/* English Subtitle */}
          <p className="mb-8 text-lg font-normal leading-7 text-white/60 sm:text-xl md:text-2xl lg:text-3xl">
            IOTA TECHNOLOGY | AI Solution for Companies
          </p>

          <a href="/software-demo" className="inline-flex">
            <button className="group relative overflow-hidden rounded-lg border-2 border-[var(--brand-primary)] bg-[var(--brand-primary)] px-8 py-3.5 transition-all duration-300 hover:bg-[var(--brand-primary-light)] sm:px-10 sm:py-4">
              <span className="relative z-10 text-sm font-semibold text-[#0a0e1a] md:text-base">
                مشاهده دموی نرم افزار
              </span>
            </button>
          </a>
        </motion.div>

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
    </section>
  );
}