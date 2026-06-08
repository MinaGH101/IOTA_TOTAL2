import { motion } from "motion/react";
import MetaBalls from "../components/ui/MetaBalls";
import ChromaGrid from "../components/ui/ChromaGrid";
import { iotaStory, iotaGoals, iotaAchievements, teamMembers } from "./data/aboutUsData";

export default function AboutUs() {
  return (
    <section id="about-us" className="relative overflow-hidden bg-background py-28">
      {/* Background Gradient Blurs */}
      <div className="absolute inset-0 opacity-30">
        <div className="absolute right-1/4 top-10 h-96 w-96 rounded-full bg-[var(--brand-primary-soft)] blur-[120px]" />
        <div className="absolute bottom-0 left-1/4 h-96 w-96 rounded-full bg-[var(--brand-secondary-soft)] blur-[120px]" />
      </div>

      <div className="relative z-10 mx-auto max-w-7xl px-6">
        {/* Story Section */}
        <motion.div
          initial={{ opacity: 0, x: 45 }}
          whileInView={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.8 }}
          viewport={{ once: true }}
          className="mb-20"
        >
          <span className="inline-block px-4 py-1 rounded-full bg-[var(--brand-primary-soft)] text-sm font-bold text-white">
            {iotaStory.eyebrow}
          </span>
          <h1 className="mt-6 text-4xl lg:text-6xl font-extrabold text-white">{iotaStory.title}</h1>
          <p className="mt-4 text-lg text-gray-300">{iotaStory.description}</p>
          <p className="mt-2 text-lg text-gray-300">{iotaStory.secondDescription}</p>
        </motion.div>

        {/* Goals Section */}
        <div className="mb-20">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-6">اهداف آیوتا</h2>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {iotaGoals.map((goal) => (
              <motion.div
                key={goal.id}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: goal.id * 0.1 }}
                className="p-6 rounded-2xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-card via-secondary to-background shadow-[0_0_50px_rgba(0,0,0,0.2)]"
              >
                <span className="text-2xl font-bold text-primary">{String(goal.id).padStart(2, "0")}</span>
                <h3 className="mt-2 text-xl font-semibold text-white">{goal.title}</h3>
                <p className="mt-1 text-gray-300">{goal.description}</p>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Achievements Section */}
        <div className="mb-20">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-6">دستاوردها</h2>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {iotaAchievements.map((achieve) => (
              <motion.div
                key={achieve.id}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: achieve.id * 0.1 }}
                className="p-6 rounded-2xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-card via-secondary to-background shadow-[0_0_50px_rgba(0,0,0,0.2)]"
              >
                <strong className="text-2xl font-bold text-primary">{achieve.value}</strong>
                <h3 className="mt-2 text-xl font-semibold text-white">{achieve.label}</h3>
                <p className="mt-1 text-gray-300">{achieve.description}</p>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Team Section */}
        <div className="mb-20">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-6">تیم آیوتا</h2>
          <p className="mb-6 text-gray-300">تیم آیوتا از متخصصان هوش مصنوعی، توسعه نرم‌افزار، تحلیل داده و طراحی محصول تشکیل شده است.</p>
          <div style={{ height: "600px", position: "relative" }}>
            <ChromaGrid
              items={teamMembers}
              radius={300}
              damping={0.45}
              fadeOut={0.6}
              ease="power3.out"
            />
          </div>
        </div>
      </div>

      {/* MetaBalls Background */}
      <MetaBalls color="#ffffff" />
    </section>
  );
}