import { motion } from "motion/react";
import { Building2, Github, Instagram, Linkedin, Send } from "lucide-react";

const footerLinks = {
  "لینک‌های مفید": ["درباره ما", "مقالات", "تماس با ما", "دموی نرم افزار"],
  "حساب من": ["حساب من", "اطلاعات شخصی"],
  "محصولات": ["نرم‌افزار", "تحلیل داده", "مدل دیجیتال"],
  "خدمات": ["پایش هوشمند تجهیزات", "دوقلوی دیجیتال فرآیند", "مدیریت و تحلیل داده", "بهینه‌سازی فرآیند"],
};

const socialLinks = [
  { icon: Linkedin, href: "#", label: "LinkedIn" },
  { icon: Github, href: "#", label: "GitHub" },
  { icon: Instagram, href: "#", label: "Instagram" },
  { icon: Send, href: "#", label: "Telegram" },
];

export function Footer() {
  return (
    <footer dir="rtl" className="relative bg-background pb-8 pt-20">
      {/* Top Border with Brand Line */}
      <div className="absolute left-0 top-0 h-[2px] w-full bg-gradient-to-r from-transparent via-[var(--brand-primary)] to-transparent" />

      <div className="mx-auto max-w-7xl px-6">
        {/* Main Footer Content */}
        <div className="grid grid-cols-1 gap-12 pb-12 md:grid-cols-2 lg:grid-cols-6">
          {/* Brand Column */}
          <div className="lg:col-span-2">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              viewport={{ once: true }}
            >
              <div className="mb-6 flex items-center gap-3">
                <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-gradient-to-br from-[var(--brand-primary)] to-[var(--brand-primary-light)]">
                  <Building2 className="h-7 w-7 text-background" />
                </div>
                <div>
                  <div className="text-xl font-semibold text-foreground">
                    iota
                  </div>
                  <div className="text-xs text-[var(--brand-primary)]">
                    گروه هوش مصنوعی یوتا
                  </div>
                </div>
              </div>
              <p className="mb-6 text-sm text-muted-foreground" style={{ lineHeight: 1.9 }}>
                گروه هوش مصنوعی یوتا با هدف توسعه‌ و بکارگیری هوش مصنوعی در صنعت، از سال 1399 کار خود را آغاز کرد و با کمک ابزار هوش مصنوعی، داده‌های هر صنعت را در راستای رفع چالش‌های همان صنعت به‌کار می‌گیرد.
              </p>

              {/* Social Links */}
              <div className="flex gap-3">
                {socialLinks.map((social, index) => {
                  const Icon = social.icon;
                  return (
                    <motion.a
                      key={index}
                      href={social.href}
                      aria-label={social.label}
                      whileHover={{ scale: 1.1, y: -2 }}
                      className="flex h-10 w-10 items-center justify-center rounded-lg border border-[var(--brand-primary-border)] bg-secondary/30 backdrop-blur-sm transition-all duration-300 hover:border-[var(--brand-primary)] hover:bg-[var(--brand-primary-soft)] hover:shadow-[0_0_20px_var(--brand-glow)]"
                    >
                      <Icon className="h-5 w-5 text-[var(--brand-primary)]" />
                    </motion.a>
                  );
                })}
              </div>
            </motion.div>
          </div>

          {/* Links Columns */}
          {Object.entries(footerLinks).map(([title, links], columnIndex) => (
            <motion.div
              key={title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: columnIndex * 0.1 }}
              viewport={{ once: true }}
            >
              <h4 className="mb-4 font-semibold text-foreground">
                {title}
              </h4>
              <ul className="space-y-3">
                {links.map((link, index) => (
                  <li key={index}>
                    <a
                      href="#"
                      className="group inline-flex items-center text-sm text-muted-foreground transition-colors duration-300 hover:text-[var(--brand-primary)]"
                    >
                      <span className="relative">
                        {link}
                        <span className="absolute bottom-0 right-0 h-[1px] w-0 bg-[var(--brand-primary)] transition-all duration-300 group-hover:w-full" />
                      </span>
                    </a>
                  </li>
                ))}
              </ul>
            </motion.div>
          ))}
        </div>

        {/* Bottom Bar */}
        <div className="border-t border-[var(--brand-primary-border)] pt-8">
          <div className="flex flex-col items-center justify-between gap-4 md:flex-row">
            <motion.div
              initial={{ opacity: 0 }}
              whileInView={{ opacity: 1 }}
              transition={{ duration: 0.6 }}
              viewport={{ once: true }}
              className="text-sm text-muted-foreground"
            >
              © 2024 IOTA Technology - All Rights Reserved.
            </motion.div>

            <motion.div
              initial={{ opacity: 0 }}
              whileInView={{ opacity: 1 }}
              transition={{ duration: 0.6, delay: 0.1 }}
              viewport={{ once: true }}
              className="flex gap-6 text-sm"
            >
              <a href="#" className="text-muted-foreground transition-colors duration-300 hover:text-[var(--brand-primary)]">
                تماس: 09050815070
              </a>
              <a href="#" className="text-muted-foreground transition-colors duration-300 hover:text-[var(--brand-primary)]">
                iota.technology.co@gmail.com
              </a>
              <a href="#" className="text-muted-foreground transition-colors duration-300 hover:text-[var(--brand-primary)]">
                دموی نرم‌افزار
              </a>
            </motion.div>
          </div>

          {/* Company Slogan */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            viewport={{ once: true }}
            className="mt-6 text-center"
          >
            <p className="text-sm italic text-[var(--brand-primary)]/70">
              «یوتا، تپش هوشمند صنعت شما»
            </p>
          </motion.div>
        </div>
      </div>
    </footer>
  );
}
