import { motion } from "motion/react";
import { useEffect, useState } from "react";
import { Building2, Menu, Moon, Sun, UserRound, X } from "lucide-react";

const navLinks = [
  { label: "خانه", href: "/#home" },
  { label: "دموی نرم‌افزار", href: "/software-demo" },
  { label: "خدمات", href: "/#services" },
  { label: "پروژه ها", href: "/#projects" },
  { label: "مقالات", href: "/#articles" },
  { label: "اخبار", href: "/#news" },
  { label: "درباره ما", href: "/#about" },
  { label: "تماس با ما", href: "/#contact" },
];

export function Navigation() {
  const [isScrolled, setIsScrolled] = useState(false);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const [theme, setTheme] = useState<"dark" | "light">("dark");

  useEffect(() => {
    document.documentElement.classList.toggle("light-theme", theme === "light");
    document.documentElement.classList.toggle("dark", theme === "dark");
  }, [theme]);

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 50);
    };

    window.addEventListener("scroll", handleScroll);
    handleScroll();

    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  const toggleTheme = () => {
    setTheme((current) => (current === "dark" ? "light" : "dark"));
  };

  const navBackground =
    theme === "dark" ? "rgba(10, 14, 26, 0.82)" : "rgba(243, 248, 251, 0.86)";

  return (
    <>
      <motion.nav
        initial={{ y: -100, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 0.6 }}
        className="fixed left-0 right-0 top-0 z-50 px-4 pt-4"
      >
        <div
          className={`mx-auto max-w-7xl rounded-2xl border px-5 py-3 backdrop-blur-xl transition-all duration-300 md:px-6 ${
            isScrolled
              ? "border-[var(--brand-primary-border)] shadow-lg shadow-black/10"
              : "border-transparent"
          }`}
          style={{ background: isScrolled ? navBackground : "transparent" }}
        >
          <div className="flex items-center justify-between gap-4">
            <a href="/#home" className="flex items-center gap-3">
              <span className="flex h-11 w-11 items-center justify-center rounded-xl border border-[var(--brand-primary-border)] bg-secondary/40 text-[var(--brand-primary)] backdrop-blur-sm">
                <Building2 className="h-5 w-5" />
              </span>
              <span className="flex flex-col leading-none">
                <span className="text-lg font-semibold text-foreground">iota</span>
                <span className="mt-1 hidden text-xs text-muted-foreground sm:block">
                  گروه هوش مصنوعی یوتا
                </span>
              </span>
            </a>

            <div className="hidden items-center gap-7 md:flex">
              {navLinks.map((link) => (
                <a
                  key={link.href}
                  href={link.href}
                  className="text-sm font-medium text-muted-foreground transition-colors duration-300 hover:text-[var(--brand-primary)]"
                >
                  {link.label}
                </a>
              ))}
            </div>

            <div className="hidden items-center gap-3 md:flex">
              <button
                type="button"
                onClick={toggleTheme}
                className="flex h-10 w-10 items-center justify-center rounded-lg border border-[var(--brand-primary-border)] bg-secondary/40 text-[var(--brand-primary)] backdrop-blur-sm transition-colors duration-300 hover:border-[var(--brand-primary)]"
                aria-label="Toggle theme"
              >
                {theme === "dark" ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
              </button>


              <a
                href="/profile"
                className="flex h-10 w-10 items-center justify-center rounded-lg border border-[var(--brand-primary-border)] bg-secondary/40 text-[var(--brand-primary)] backdrop-blur-sm transition-colors duration-300 hover:border-[var(--brand-primary)]"
                aria-label="User profile"
              >
                <UserRound className="h-4 w-4" />
              </a>

              <a
                href="/login"
                className="inline-flex items-center gap-2 rounded-lg bg-[var(--brand-primary)] px-5 py-2.5 text-sm font-semibold text-background transition-all duration-300 hover:scale-105 hover:shadow-lg hover:shadow-[var(--brand-primary)]/25"
              >
                <UserRound className="h-4 w-4" />
                ورود / ثبت‌نام
              </a>
            </div>

            <div className="flex items-center gap-2 md:hidden">
              <button
                type="button"
                onClick={toggleTheme}
                className="flex h-10 w-10 items-center justify-center rounded-lg border border-[var(--brand-primary-border)] bg-secondary/40 text-[var(--brand-primary)] backdrop-blur-sm transition-colors duration-300 hover:border-[var(--brand-primary)]"
                aria-label="Toggle theme"
              >
                {theme === "dark" ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
              </button>

              <button
                type="button"
                onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
                className="flex h-10 w-10 items-center justify-center rounded-lg border border-[var(--brand-primary-border)] bg-secondary/40 text-[var(--brand-primary)] backdrop-blur-sm transition-colors duration-300 hover:border-[var(--brand-primary)]"
                aria-label="Toggle menu"
              >
                {isMobileMenuOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
              </button>
            </div>
          </div>

          {isMobileMenuOpen && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="overflow-hidden md:hidden"
            >
              <div className="mt-5 space-y-1 border-t border-[var(--brand-primary-border)] pt-5">
                {navLinks.map((link, index) => (
                  <motion.a
                    key={link.href}
                    href={link.href}
                    onClick={() => setIsMobileMenuOpen(false)}
                    initial={{ opacity: 0, x: 20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ duration: 0.3, delay: index * 0.06 }}
                    className="block border-r-2 border-[var(--brand-primary-border)] py-3 pr-4 text-base font-medium text-muted-foreground transition-all duration-300 hover:border-[var(--brand-primary)] hover:text-[var(--brand-primary)]"
                  >
                    {link.label}
                  </motion.a>
                ))}


                <motion.a
                  href="/profile"
                  onClick={() => setIsMobileMenuOpen(false)}
                  initial={{ opacity: 0, x: 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.3, delay: navLinks.length * 0.06 }}
                  className="block border-r-2 border-[var(--brand-primary-border)] py-3 pr-4 text-base font-medium text-muted-foreground transition-all duration-300 hover:border-[var(--brand-primary)] hover:text-[var(--brand-primary)]"
                >
                  پروفایل کاربری
                </motion.a>

                <motion.a
                  href="/login"
                  onClick={() => setIsMobileMenuOpen(false)}
                  initial={{ opacity: 0, x: 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.3, delay: navLinks.length * 0.06 }}
                  className="mt-4 block rounded-xl bg-[var(--brand-primary)] px-5 py-3 text-center text-sm font-semibold text-background"
                >
                  ورود / ثبت‌نام
                </motion.a>
              </div>
            </motion.div>
          )}
        </div>
      </motion.nav>

      {isMobileMenuOpen && (
        <button
          type="button"
          onClick={() => setIsMobileMenuOpen(false)}
          className="fixed inset-0 z-30 bg-black/50 backdrop-blur-sm md:hidden"
          aria-label="Close menu"
        />
      )}
    </>
  );
}
