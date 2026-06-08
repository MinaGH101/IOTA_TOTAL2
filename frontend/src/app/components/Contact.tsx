import { motion } from "motion/react";
import { useInView } from "motion/react";
import { useRef, useState } from "react";
import { Mail, MapPin, Phone, Send } from "lucide-react";
import contactImage from "../../assets/b-bggg.jpg";

const offices = [
  { city: "تماس با ما", address: "برای مشاوره رایگان با ما تماس بگیرید", phone: "09050815070" },
  { city: "ایمیل", address: "ارتباط با گروه هوش مصنوعی یوتا", phone: "iota.technology.co@gmail.com" },
  { city: "خدمات یوتا", address: "هوش مصنوعی، یادگیری ماشین و یادگیری عمیق", phone: "09050815070" },
  { city: "پشتیبانی", address: "پشتیبانی همیشگی پروژه‌ها", phone: "iota.technology.co@gmail.com" },
];

export function Contact() {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, amount: 0.2 });
  const [focusedField, setFocusedField] = useState<string | null>(null);

  return (
    <section
      id="contact"
      dir="rtl"
      className="relative bg-gradient-to-b from-card to-background py-32"
      ref={ref}
    >
      {/* Background Skyline */}
      <div className="absolute inset-0 opacity-10">
        <img
          src={contactImage}
          alt="City skyline"
          className="h-full w-full object-cover"
        />
      </div>

      <div className="relative z-10 mx-auto max-w-7xl px-6">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={isInView ? { opacity: 1, y: 0 } : {}}
          transition={{ duration: 0.8 }}
          className="mb-20 text-center"
        >
          <span className="mb-4 inline-block text-sm font-medium uppercase tracking-wider text-[var(--brand-primary)]">
            با ما در ارتباط باشید
          </span>
          <h2
            className="mb-6 text-4xl font-semibold text-foreground md:text-5xl"
            style={{ lineHeight: 1.35 }}
          >
            برای مشاوره رایگان
            <span className="block text-[var(--brand-primary)]">با ما تماس بگیرید</span>
          </h2>
          <p className="mx-auto max-w-3xl text-base text-muted-foreground md:text-lg" style={{ lineHeight: 1.9 }}>
            گروه هوش مصنوعی یوتا آماده ارائه و پیاده‌سازی راهکار چالش‌های صنعتی به کمک ابزار هوش مصنوعی است.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 gap-12 lg:grid-cols-2">
          {/* Contact Form */}
          <motion.div
            initial={{ opacity: 0, x: 50 }}
            animate={isInView ? { opacity: 1, x: 0 } : {}}
            transition={{ duration: 0.8 }}
            className="rounded-2xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-secondary/40 to-card/40 p-8 backdrop-blur-sm"
          >
            <form className="space-y-6">
              <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
                <div className="relative">
                  <label className="mb-2 block text-sm font-medium text-muted-foreground">
                    نام
                  </label>
                  <input
                    type="text"
                    onFocus={() => setFocusedField("firstName")}
                    onBlur={() => setFocusedField(null)}
                    className="w-full rounded-lg border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-foreground transition-all duration-300 placeholder:text-muted-foreground/60 focus:border-[var(--brand-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary-soft)]"
                    placeholder="نام شما"
                  />
                  {focusedField === "firstName" && (
                    <motion.div
                      layoutId="inputGlow"
                      className="absolute inset-0 -z-10 rounded-lg bg-[var(--brand-primary-soft)] blur-md"
                      transition={{ duration: 0.2 }}
                    />
                  )}
                </div>

                <div className="relative">
                  <label className="mb-2 block text-sm font-medium text-muted-foreground">
                    نام خانوادگی
                  </label>
                  <input
                    type="text"
                    onFocus={() => setFocusedField("lastName")}
                    onBlur={() => setFocusedField(null)}
                    className="w-full rounded-lg border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-foreground transition-all duration-300 placeholder:text-muted-foreground/60 focus:border-[var(--brand-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary-soft)]"
                    placeholder="نام خانوادگی"
                  />
                  {focusedField === "lastName" && (
                    <motion.div
                      layoutId="inputGlow"
                      className="absolute inset-0 -z-10 rounded-lg bg-[var(--brand-primary-soft)] blur-md"
                      transition={{ duration: 0.2 }}
                    />
                  )}
                </div>
              </div>

              <div className="relative">
                <label className="mb-2 block text-sm font-medium text-muted-foreground">
                  ایمیل
                </label>
                <input
                  type="email"
                  onFocus={() => setFocusedField("email")}
                  onBlur={() => setFocusedField(null)}
                  className="w-full rounded-lg border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-foreground transition-all duration-300 placeholder:text-muted-foreground/60 focus:border-[var(--brand-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary-soft)]"
                  placeholder="name@company.com"
                />
                {focusedField === "email" && (
                  <motion.div
                    layoutId="inputGlow"
                    className="absolute inset-0 -z-10 rounded-lg bg-[var(--brand-primary-soft)] blur-md"
                    transition={{ duration: 0.2 }}
                  />
                )}
              </div>

              <div className="relative">
                <label className="mb-2 block text-sm font-medium text-muted-foreground">
                  نوع خدمت
                </label>
                <select
                  onFocus={() => setFocusedField("projectType")}
                  onBlur={() => setFocusedField(null)}
                  className="w-full rounded-lg border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-foreground transition-all duration-300 focus:border-[var(--brand-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary-soft)]"
                >
                  <option value="">انتخاب خدمت</option>
                  <option value="monitoring">پایش هوشمند تجهیزات</option>
                  <option value="digital-twin">دوقلوی دیجیتال فرآیند</option>
                  <option value="data">مدیریت و تحلیل داده</option>
                  <option value="optimization">بهینه‌سازی فرآیند</option>
                </select>
                {focusedField === "projectType" && (
                  <motion.div
                    layoutId="inputGlow"
                    className="absolute inset-0 -z-10 rounded-lg bg-[var(--brand-primary-soft)] blur-md"
                    transition={{ duration: 0.2 }}
                  />
                )}
              </div>

              <div className="relative">
                <label className="mb-2 block text-sm font-medium text-muted-foreground">
                  پیام
                </label>
                <textarea
                  onFocus={() => setFocusedField("message")}
                  onBlur={() => setFocusedField(null)}
                  rows={5}
                  className="w-full rounded-lg border border-[var(--brand-primary-border)] bg-background/50 px-4 py-3 text-foreground transition-all duration-300 placeholder:text-muted-foreground/60 focus:border-[var(--brand-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--brand-primary-soft)]"
                  placeholder="کمی درباره چالش صنعتی یا نیاز سازمان خود بنویسید..."
                />
                {focusedField === "message" && (
                  <motion.div
                    layoutId="inputGlow"
                    className="absolute inset-0 -z-10 rounded-lg bg-[var(--brand-primary-soft)] blur-md"
                    transition={{ duration: 0.2 }}
                  />
                )}
              </div>

              <button
                type="submit"
                className="group flex w-full items-center justify-center gap-3 rounded-lg border-2 border-[var(--brand-primary)] bg-[var(--brand-primary)] px-8 py-4 font-medium text-background transition-all duration-300 hover:bg-[var(--brand-primary-light)] hover:shadow-[0_0_30px_var(--brand-glow)]"
              >
                ارسال پیام
                <Send className="h-5 w-5 transition-transform duration-300 group-hover:-translate-x-1" />
              </button>
            </form>
          </motion.div>

          {/* Contact Information */}
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={isInView ? { opacity: 1, x: 0 } : {}}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="space-y-8"
          >
            {/* Offices */}
            <div className="rounded-2xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-secondary/40 to-card/40 p-8 backdrop-blur-sm">
              <h3 className="mb-6 flex items-center gap-3 text-xl font-semibold text-foreground">
                <MapPin className="h-6 w-6 text-[var(--brand-primary)]" />
                تماس با ما
              </h3>
              <div className="space-y-6">
                {offices.map((office, index) => (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, y: 20 }}
                    animate={isInView ? { opacity: 1, y: 0 } : {}}
                    transition={{ duration: 0.5, delay: 0.3 + index * 0.1 }}
                    className="group border-r-2 border-[var(--brand-primary-border)] pr-4 transition-all duration-300 hover:border-[var(--brand-primary)]"
                  >
                    <div className="mb-1 font-medium text-[var(--brand-primary)]">
                      {office.city}
                    </div>
                    <div className="text-sm text-muted-foreground">{office.address}</div>
                    <div className="mt-1 text-sm text-muted-foreground/75">{office.phone}</div>
                  </motion.div>
                ))}
              </div>
            </div>

            {/* Contact Cards */}
            <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={isInView ? { opacity: 1, y: 0 } : {}}
                transition={{ duration: 0.5, delay: 0.7 }}
                className="group rounded-xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-secondary/40 to-card/40 p-6 backdrop-blur-sm transition-all duration-300 hover:border-[var(--brand-primary-border-strong)] hover:shadow-[0_0_20px_var(--brand-glow)]"
              >
                <Phone className="mb-3 h-8 w-8 text-[var(--brand-primary)]" />
                <div className="mb-1 font-medium text-foreground">تلفن</div>
                <div className="text-sm text-muted-foreground">09050815070</div>
              </motion.div>

              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={isInView ? { opacity: 1, y: 0 } : {}}
                transition={{ duration: 0.5, delay: 0.8 }}
                className="group rounded-xl border border-[var(--brand-primary-border)] bg-gradient-to-br from-secondary/40 to-card/40 p-6 backdrop-blur-sm transition-all duration-300 hover:border-[var(--brand-primary-border-strong)] hover:shadow-[0_0_20px_var(--brand-glow)]"
              >
                <Mail className="mb-3 h-8 w-8 text-[var(--brand-primary)]" />
                <div className="mb-1 font-medium text-foreground">ایمیل</div>
                <div className="text-sm text-muted-foreground">iota.technology.co@gmail.com</div>
              </motion.div>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
