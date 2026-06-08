import { motion } from "motion/react";
import { useState } from "react";
import type { FormEvent } from "react";
import { useLocation, useNavigate } from "react-router";
import {
  ArrowLeft,
  CheckCircle2,
  Eye,
  EyeOff,
  LockKeyhole,
  Mail,
  ShieldCheck,
  Sparkles,
  User,
} from "lucide-react";
import Orb from "./ui/Orb";
import SideRays from "./ui/SideRays";

type AuthMode = "login" | "register";

type AuthPageProps = {
  mode?: AuthMode;
};

type TokenResponse = {
  access_token: string;
  refresh_token: string;
  token_type: string;
};

const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1").replace(/\/$/, "");

const benefits = [
  "دسترسی به داشبورد اختصاصی محصولات و دموها",
  "پیگیری درخواست‌ها و پروژه‌های ثبت‌شده",
  "دریافت پیشنهادهای هوشمند متناسب با کسب‌وکار شما",
];

async function readApiError(response: Response) {
  try {
    const data = await response.json();

    if (Array.isArray(data?.detail)) {
      return data.detail
        .map((item: { msg?: string }) => item.msg)
        .filter(Boolean)
        .join("، ");
    }

    if (typeof data?.detail === "string") {
      return data.detail;
    }

    if (typeof data?.message === "string") {
      return data.message;
    }
  } catch {
    // Ignore JSON parse errors and return a generic message below.
  }

  return "خطایی رخ داد. لطفا دوباره تلاش کنید.";
}

export function AuthPage({ mode }: AuthPageProps) {
  const location = useLocation();
  const routeMode: AuthMode = location.pathname.includes("register") ? "register" : "login";
  const [activeMode, setActiveMode] = useState<AuthMode>(mode ?? routeMode);
  const isRegister = activeMode === "register";
  const [showPassword, setShowPassword] = useState(false);
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [acceptedTerms, setAcceptedTerms] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const navigate = useNavigate();

  const saveTokens = (tokens: TokenResponse) => {
    localStorage.setItem("access_token", tokens.access_token);
    localStorage.setItem("refresh_token", tokens.refresh_token);
    localStorage.setItem("token_type", tokens.token_type || "bearer");
  };

  const loginUser = async () => {
    const body = new URLSearchParams();
    body.set("username", email.trim());
    body.set("password", password);

    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body,
    });

    if (!response.ok) {
      throw new Error(await readApiError(response));
    }

    const tokens = (await response.json()) as TokenResponse;
    saveTokens(tokens);
  };

  const registerUser = async () => {
    const cleanName = fullName.trim();
    const [firstName, ...restName] = cleanName.split(/\s+/);
    const lastName = restName.join(" ") || firstName;

    const response = await fetch(`${API_BASE_URL}/auth/register`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        email: email.trim(),
        password,
        first_name: firstName,
        last_name: lastName,
      }),
    });

    if (!response.ok) {
      throw new Error(await readApiError(response));
    }
  };

  const handleAuthSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    setErrorMessage("");

    if (isRegister && !fullName.trim()) {
      setErrorMessage("لطفا نام و نام خانوادگی را وارد کنید.");
      return;
    }

    if (!email.trim()) {
      setErrorMessage("لطفا ایمیل را وارد کنید.");
      return;
    }

    if (!password) {
      setErrorMessage("لطفا رمز عبور را وارد کنید.");
      return;
    }

    if (isRegister && password.length < 8) {
      setErrorMessage("رمز عبور باید حداقل ۸ کاراکتر باشد.");
      return;
    }

    if (isRegister && !acceptedTerms) {
      setErrorMessage("برای ثبت‌نام باید قوانین استفاده و سیاست حریم خصوصی را بپذیرید.");
      return;
    }

    try {
      setIsSubmitting(true);

      if (isRegister) {
        await registerUser();
      }

      await loginUser();
      navigate("/profile");
    } catch (error) {
      setErrorMessage(error instanceof Error ? error.message : "خطایی رخ داد. لطفا دوباره تلاش کنید.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <main className="relative min-h-screen overflow-hidden bg-black px-6 pb-16 pt-32 text-white md:px-10">
      {/* Background */}
      <div className="absolute inset-0">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_12%,rgba(99,102,241,0.26),transparent_34%),linear-gradient(180deg,rgba(0,0,0,0.72),rgba(0,0,0,1))]" />

        <div className="pointer-events-none absolute inset-x-0 top-0 h-[720px] opacity-80">
          <SideRays
            speed={2.2}
            rayColor1="#EAB308"
            rayColor2="#96c8ff"
            intensity={1.5}
            spread={0.55}
            origin="top-right"
            tilt={0}
            saturation={1.35}
            blend={0.74}
            falloff={1.8}
            opacity={0.72}
          />
        </div>
      </div>

      {/* Moving Particles */}
      <div className="pointer-events-none absolute inset-0 z-[1] overflow-hidden">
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

      <section className="relative z-10 mx-auto grid min-h-[calc(100vh-9rem)] w-full max-w-7xl items-center gap-10 lg:grid-cols-[0.92fr_1.08fr]">
        {/* Form Card */}
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.75 }}
          className="order-2 rounded-[2rem] border border-white/10 bg-white/[0.06] p-5 shadow-2xl shadow-black/30 backdrop-blur-2xl sm:p-7 lg:order-1"
        >
          <div className="mb-7 flex items-center justify-between gap-4">
            <div className="flex rounded-2xl border border-white/10 bg-black/30 p-1">
              <button
                type="button"
                onClick={() => {
                  setActiveMode("login");
                  setErrorMessage("");
                }}
                className={`rounded-xl px-5 py-2.5 text-sm font-semibold transition-all duration-300 ${
                  !isRegister
                    ? "bg-[var(--brand-primary)] text-black shadow-lg shadow-[var(--brand-primary)]/20"
                    : "text-white/60 hover:text-white"
                }`}
              >
                ورود
              </button>
              <button
                type="button"
                onClick={() => {
                  setActiveMode("register");
                  setErrorMessage("");
                }}
                className={`rounded-xl px-5 py-2.5 text-sm font-semibold transition-all duration-300 ${
                  isRegister
                    ? "bg-[var(--brand-primary)] text-black shadow-lg shadow-[var(--brand-primary)]/20"
                    : "text-white/60 hover:text-white"
                }`}
              >
                ثبت‌نام
              </button>
            </div>

            <span className="flex h-11 w-11 items-center justify-center rounded-2xl border border-[var(--brand-primary-border)] bg-[var(--brand-primary)]/10 text-[var(--brand-primary)]">
              <LockKeyhole className="h-5 w-5" />
            </span>
          </div>

          <div className="mb-8 text-right" dir="rtl">
            <p className="mb-3 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-[var(--brand-primary)]/10 px-4 py-2 text-xs font-semibold text-[var(--brand-primary)]">
              <ShieldCheck className="h-4 w-4" />
              فضای امن کاربران یوتا
            </p>
            <h1 className="text-3xl font-semibold leading-[1.35] sm:text-4xl">
              {isRegister ? "ساخت حساب کاربری" : "ورود به حساب کاربری"}
            </h1>
            <p className="mt-3 text-sm leading-7 text-white/62 sm:text-base">
              {isRegister
                ? "برای دریافت دمو، مدیریت درخواست‌ها و مشاهده وضعیت پروژه‌ها، حساب خود را ایجاد کنید."
                : "برای مشاهده پروفایل، پیگیری دموها و مدیریت درخواست‌های خود وارد شوید."}
            </p>
          </div>

          <form className="space-y-4" dir="rtl" onSubmit={handleAuthSubmit}>
            {isRegister && (
              <label className="block text-right">
                <span className="mb-2 block text-sm font-medium text-white/72">نام و نام خانوادگی</span>
                <span className="flex items-center gap-3 rounded-2xl border border-white/10 bg-black/35 px-4 py-3.5 transition-all duration-300 focus-within:border-[var(--brand-primary)]">
                  <User className="h-5 w-5 text-[var(--brand-primary)]" />
                  <input
                    type="text"
                    placeholder="مثلا: مینا احمدی"
                    value={fullName}
                    onChange={(event) => setFullName(event.target.value)}
                    className="w-full bg-transparent text-sm text-white outline-none placeholder:text-white/35"
                  />
                </span>
              </label>
            )}

            <label className="block text-right">
              <span className="mb-2 block text-sm font-medium text-white/72">ایمیل</span>
              <span className="flex items-center gap-3 rounded-2xl border border-white/10 bg-black/35 px-4 py-3.5 transition-all duration-300 focus-within:border-[var(--brand-primary)]">
                <Mail className="h-5 w-5 text-[var(--brand-primary)]" />
                <input
                  type="email"
                  placeholder="name@example.com"
                  value={email}
                  onChange={(event) => setEmail(event.target.value)}
                  className="w-full bg-transparent text-left text-sm text-white outline-none placeholder:text-white/35"
                  dir="ltr"
                />
              </span>
            </label>

            <label className="block text-right">
              <span className="mb-2 block text-sm font-medium text-white/72">رمز عبور</span>
              <span className="flex items-center gap-3 rounded-2xl border border-white/10 bg-black/35 px-4 py-3.5 transition-all duration-300 focus-within:border-[var(--brand-primary)]">
                <LockKeyhole className="h-5 w-5 text-[var(--brand-primary)]" />
                <input
                  type={showPassword ? "text" : "password"}
                  placeholder="••••••••"
                  value={password}
                  onChange={(event) => setPassword(event.target.value)}
                  className="w-full bg-transparent text-left text-sm text-white outline-none placeholder:text-white/35"
                  dir="ltr"
                />
                <button
                  type="button"
                  onClick={() => setShowPassword((value) => !value)}
                  className="text-white/45 transition-colors hover:text-white"
                  aria-label="Toggle password visibility"
                >
                  {showPassword ? <EyeOff className="h-5 w-5" /> : <Eye className="h-5 w-5" />}
                </button>
              </span>
            </label>

            {isRegister && (
              <label className="flex items-start gap-3 rounded-2xl border border-white/10 bg-white/[0.04] p-4 text-right text-sm leading-7 text-white/62">
                <input
                  type="checkbox"
                  checked={acceptedTerms}
                  onChange={(event) => setAcceptedTerms(event.target.checked)}
                  className="mt-1 accent-[var(--brand-primary)]"
                />
                <span>با ثبت‌نام، قوانین استفاده و سیاست حریم خصوصی یوتا را می‌پذیرم.</span>
              </label>
            )}

            {errorMessage && (
              <div className="rounded-2xl border border-red-500/30 bg-red-500/10 p-4 text-right text-sm leading-7 text-red-100">
                {errorMessage}
              </div>
            )}

            {!isRegister && (
              <div className="flex items-center justify-between gap-4 text-sm">
                <button
                  type="button"
                  onClick={() => {
                    setActiveMode("register");
                    setErrorMessage("");
                  }}
                  className="text-[var(--brand-primary)] transition-colors hover:text-white"
                >
                  حساب ندارید؟ ثبت‌نام کنید
                </button>
                <a href="#" className="text-white/55 transition-colors hover:text-white">
                  فراموشی رمز عبور
                </a>
              </div>
            )}

            <button
              type="submit"
              disabled={isSubmitting}
              className="group mt-2 flex w-full items-center justify-center gap-2 rounded-2xl bg-[var(--brand-primary)] px-6 py-4 text-sm font-bold text-black shadow-xl shadow-[var(--brand-primary)]/20 transition-all duration-300 hover:-translate-y-1 hover:bg-[var(--brand-primary-light)] disabled:cursor-not-allowed disabled:opacity-60 disabled:hover:translate-y-0"
            >
              {isSubmitting ? "در حال ارسال..." : isRegister ? "ایجاد حساب کاربری" : "ورود به پنل کاربری"}
              <ArrowLeft className="h-5 w-5 transition-transform duration-300 group-hover:-translate-x-1" />
            </button>
          </form>
        </motion.div>

        {/* Visual / Copy */}
        <motion.div
          initial={{ opacity: 0, y: 28 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.75, delay: 0.1 }}
          className="order-1 relative flex min-h-[360px] items-center justify-center lg:order-2 lg:min-h-[620px]"
        >
          <div className="pointer-events-none absolute inset-0 flex items-center justify-center opacity-90">
            <div className="h-[420px] w-full max-w-[620px] sm:h-[520px]">
              <Orb
                hoverIntensity={0.6}
                rotateOnHover
                hue={315}
                forceHoverState={false}
                backgroundColor="#000000"
              />
            </div>
          </div>

          <div className="relative z-10 mx-auto max-w-xl text-center lg:text-right" dir="rtl">
            <p className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/[0.06] px-4 py-2 text-xs font-semibold text-white/72 backdrop-blur-xl">
              <Sparkles className="h-4 w-4 text-[var(--brand-primary)]" />
              پروفایل هوشمند، تجربه اختصاصی
            </p>
            <h2 className="text-4xl font-semibold leading-[1.25] sm:text-5xl lg:text-6xl">
              مسیر هوشمند کسب‌وکار شما از اینجا شروع می‌شود.
            </h2>
            <p className="mt-5 text-base leading-8 text-white/62 sm:text-lg">
              حساب کاربری یوتا برای مدیریت دموها، گفتگوها، پروژه‌ها و پیشنهادهای هوشمند طراحی شده است.
            </p>

            <div className="mt-8 grid gap-3 sm:grid-cols-3 lg:grid-cols-1">
              {benefits.map((item) => (
                <div
                  key={item}
                  className="flex items-start gap-3 rounded-2xl border border-white/10 bg-black/30 p-4 text-right backdrop-blur-xl"
                >
                  <CheckCircle2 className="mt-1 h-5 w-5 shrink-0 text-[var(--brand-primary)]" />
                  <span className="text-sm leading-7 text-white/72">{item}</span>
                </div>
              ))}
            </div>
          </div>
        </motion.div>
      </section>
    </main>
  );
}
