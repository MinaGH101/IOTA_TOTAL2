import { motion } from "motion/react";
import { useEffect, useMemo, useState } from "react";
import type { LucideIcon } from "lucide-react";
import {
  ArrowLeft,
  Bell,
  Bot,
  CalendarCheck,
  CheckCircle2,
  Clock3,
  FileText,
  Gauge,
  LogOut,
  Mail,
  MessageSquareText,
  PenLine,
  Phone,
  ShieldCheck,
  Sparkles,
  User,
  Zap,
} from "lucide-react";
import Orb from "./ui/Orb";
import SideRays from "./ui/SideRays";

const API_BASE_URL =
  ((import.meta as any).env?.VITE_API_BASE_URL as string | undefined) ||
  "http://localhost:8000/api/v1";

const stats = [
  { label: "دموهای رزروشده", value: "۳", icon: CalendarCheck },
  { label: "درخواست‌های فعال", value: "۲", icon: Gauge },
  { label: "پیام‌های جدید", value: "۵", icon: Bell },
];

const activities = [
  {
    title: "درخواست دمو نرم‌افزار ثبت شد",
    text: "تیم یوتا زمان مناسب برای جلسه معرفی محصول را بررسی می‌کند.",
    time: "امروز، ۱۰:۳۰",
  },
  {
    title: "پیشنهاد اولیه آماده شد",
    text: "یک مسیر پیشنهادی برای اتوماسیون فرآیندهای پشتیبانی ساخته شد.",
    time: "دیروز، ۱۸:۴۵",
  },
  {
    title: "پروفایل کسب‌وکار تکمیل شد",
    text: "اطلاعات شرکت برای شخصی‌سازی تجربه دمو ذخیره شد.",
    time: "۲ روز پیش",
  },
];

const quickActions = [
  { title: "درخواست دموی جدید", text: "برای یک محصول یا سناریوی تازه دمو رزرو کنید.", icon: CalendarCheck, href: "/software-demo" },
  { title: "ارسال پیام به تیم یوتا", text: "سوال یا نیاز جدید خود را برای مشاوران ارسال کنید.", icon: MessageSquareText, href: "/#contact" },
  { title: "مشاهده مستندات", text: "فایل‌ها، گزارش‌ها و خلاصه‌های مربوط به حساب شما.", icon: FileText, href: "#documents" },
];

type PermissionResponse = {
  id: string;
  name: string;
  slug: string;
};

type RoleResponse = {
  id: string;
  name: string;
  slug: string;
  permissions?: PermissionResponse[];
};

type ProfileResponse = {
  id: string;
  user_id: string;
  first_name: string;
  last_name: string;
  phone_number?: string | null;
  iota_name?: string | null;
  address?: string | null;
  created_at: string;
  updated_at: string;
};

type UserMeResponse = {
  id: string;
  email: string;
  is_active: boolean;
  profile?: ProfileResponse | null;
  roles?: RoleResponse[];
};

type ProfileForm = {
  first_name: string;
  last_name: string;
  phone_number: string;
  iota_name: string;
  address: string;
};

const emptyProfileForm: ProfileForm = {
  first_name: "",
  last_name: "",
  phone_number: "",
  iota_name: "",
  address: "",
};

function getAccessToken() {
  return (
    localStorage.getItem("access_token") ||
    localStorage.getItem("iota_access_token") ||
    localStorage.getItem("token") ||
    ""
  );
}

function clearAuthTokens() {
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
  localStorage.removeItem("token_type");
  localStorage.removeItem("iota_access_token");
  localStorage.removeItem("iota_refresh_token");
  localStorage.removeItem("token");
}

function redirectToLogin() {
  clearAuthTokens();
  window.location.href = "/login";
}

function profileToForm(profile?: ProfileResponse | null): ProfileForm {
  return {
    first_name: profile?.first_name || "",
    last_name: profile?.last_name || "",
    phone_number: profile?.phone_number || "",
    iota_name: profile?.iota_name || "",
    address: profile?.address || "",
  };
}

async function readErrorMessage(response: Response) {
  try {
    const data = await response.json();
    if (typeof data?.detail === "string") return data.detail;
    if (Array.isArray(data?.detail)) return data.detail.map((item: any) => item?.msg || JSON.stringify(item)).join("، ");
    return JSON.stringify(data);
  } catch {
    return response.statusText || "خطای نامشخص";
  }
}

export function UserProfile() {
  const [user, setUser] = useState<UserMeResponse | null>(null);
  const [form, setForm] = useState<ProfileForm>(emptyProfileForm);
  const [isEditing, setIsEditing] = useState(false);
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  useEffect(() => {
    let isMounted = true;

    async function loadProfile() {
      const token = getAccessToken();

      if (!token) {
        redirectToLogin();
        return;
      }

      try {
        const response = await fetch(`${API_BASE_URL}/auth/me`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        });

        if (response.status === 401) {
          redirectToLogin();
          return;
        }

        if (!response.ok) {
          throw new Error(await readErrorMessage(response));
        }

        const data = (await response.json()) as UserMeResponse;

        if (!isMounted) return;

        setUser(data);
        setForm(profileToForm(data.profile));
      } catch (error) {
        if (!isMounted) return;
        setErrorMessage(error instanceof Error ? error.message : "خطا در دریافت اطلاعات پروفایل");
      } finally {
        if (isMounted) setIsLoading(false);
      }
    }

    loadProfile();

    return () => {
      isMounted = false;
    };
  }, []);

  const displayName = useMemo(() => {
    const fullName = `${user?.profile?.first_name || ""} ${user?.profile?.last_name || ""}`.trim();
    return fullName || "کاربر یوتا";
  }, [user]);

  const accountType = useMemo(() => {
    const roles = user?.roles || [];
    if (!roles.length) return "کاربر دمو";
    return roles.map((role) => role.name || role.slug).join("، ");
  }, [user]);

  const completionPercent = useMemo(() => {
    const fields = [
      user?.email,
      user?.profile?.first_name,
      user?.profile?.last_name,
      user?.profile?.phone_number,
      user?.profile?.iota_name,
      user?.profile?.address,
    ];

    const completed = fields.filter((value) => Boolean(String(value || "").trim())).length;
    return Math.round((completed / fields.length) * 100);
  }, [user]);

  function updateFormField(field: keyof ProfileForm, value: string) {
    setForm((previous) => ({ ...previous, [field]: value }));
  }

  function cancelEdit() {
    setForm(profileToForm(user?.profile));
    setIsEditing(false);
    setErrorMessage("");
    setSuccessMessage("");
  }

  async function saveProfile() {
    const token = getAccessToken();

    if (!token) {
      redirectToLogin();
      return;
    }

    setIsSaving(true);
    setErrorMessage("");
    setSuccessMessage("");

    try {
      const response = await fetch(`${API_BASE_URL}/auth/me/profile`, {
        method: "PATCH",
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          first_name: form.first_name.trim(),
          last_name: form.last_name.trim(),
          phone_number: form.phone_number.trim() || null,
          iota_name: form.iota_name.trim() || null,
          address: form.address.trim() || null,
        }),
      });

      if (response.status === 401) {
        redirectToLogin();
        return;
      }

      if (!response.ok) {
        throw new Error(await readErrorMessage(response));
      }

      const data = (await response.json()) as UserMeResponse;
      setUser(data);
      setForm(profileToForm(data.profile));
      setIsEditing(false);
      setSuccessMessage("پروفایل با موفقیت به‌روزرسانی شد.");
    } catch (error) {
      setErrorMessage(error instanceof Error ? error.message : "خطا در ذخیره اطلاعات پروفایل");
    } finally {
      setIsSaving(false);
    }
  }

  function logout() {
    clearAuthTokens();
    window.location.href = "/login";
  }

  return (
    <main className="relative min-h-screen overflow-hidden bg-black px-6 pb-16 pt-32 text-white md:px-10">
      {/* Background */}
      <div className="absolute inset-0">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_52%_8%,rgba(99,102,241,0.25),transparent_35%),linear-gradient(180deg,rgba(0,0,0,0.72),rgba(0,0,0,1))]" />
        <div className="pointer-events-none absolute inset-x-0 top-0 h-[740px] opacity-75">
          <SideRays
            speed={2.0}
            rayColor1="#EAB308"
            rayColor2="#96c8ff"
            intensity={1.45}
            spread={0.55}
            origin="top-right"
            tilt={0}
            saturation={1.35}
            blend={0.75}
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

      <section className="relative z-10 mx-auto w-full max-w-7xl" dir="rtl">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
          className="relative overflow-hidden rounded-[2rem] border border-white/10 bg-white/[0.06] p-6 shadow-2xl shadow-black/30 backdrop-blur-2xl md:p-8"
        >
          <div className="pointer-events-none absolute inset-y-0 left-0 hidden w-[42%] opacity-85 lg:block">
            <Orb
              hoverIntensity={0.5}
              rotateOnHover
              hue={315}
              forceHoverState={false}
              backgroundColor="#000000"
            />
          </div>

          <div className="relative z-10 grid gap-8 lg:grid-cols-[1fr_0.78fr] lg:items-center">
            <div>
              <p className="mb-5 inline-flex items-center gap-2 rounded-full border border-[var(--brand-primary-border)] bg-[var(--brand-primary)]/10 px-4 py-2 text-xs font-semibold text-[var(--brand-primary)]">
                <Sparkles className="h-4 w-4" />
                پنل شخصی کاربران یوتا
              </p>

              <div className="flex flex-col gap-5 sm:flex-row sm:items-center">
                <div className="flex h-24 w-24 items-center justify-center rounded-3xl border border-[var(--brand-primary-border)] bg-[var(--brand-primary)]/15 text-[var(--brand-primary)] shadow-xl shadow-[var(--brand-primary)]/10">
                  <User className="h-11 w-11" />
                </div>

                <div>
                  <h1 className="text-3xl font-semibold leading-[1.25] sm:text-4xl lg:text-5xl">
                    سلام، {isLoading ? "..." : displayName}
                  </h1>
                  <p className="mt-3 max-w-2xl text-sm leading-7 text-white/62 sm:text-base">
                    اطلاعات حساب شما از API دریافت می‌شود و ویرایش پروفایل از مسیر اختصاصی حساب کاربری ذخیره می‌شود.
                  </p>
                </div>
              </div>
            </div>

            <div className="grid gap-3 sm:grid-cols-3 lg:grid-cols-1">
              {stats.map((stat) => {
                const Icon = stat.icon;
                return (
                  <div
                    key={stat.label}
                    className="rounded-2xl border border-white/10 bg-black/32 p-4 backdrop-blur-xl"
                  >
                    <div className="mb-3 flex items-center justify-between gap-3">
                      <span className="text-sm text-white/58">{stat.label}</span>
                      <Icon className="h-5 w-5 text-[var(--brand-primary)]" />
                    </div>
                    <strong className="text-3xl font-semibold text-white">{stat.value}</strong>
                  </div>
                );
              })}
            </div>
          </div>
        </motion.div>

        <div className="mt-8 grid gap-8 lg:grid-cols-[0.74fr_1.26fr]">
          {/* Sidebar */}
          <motion.aside
            initial={{ opacity: 0, y: 24 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.08 }}
            className="space-y-6"
          >
            <div className="rounded-[1.6rem] border border-white/10 bg-white/[0.06] p-6 backdrop-blur-2xl">
              <div className="mb-5 flex items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">اطلاعات حساب</h2>
                <button
                  type="button"
                  onClick={() => setIsEditing(true)}
                  className="flex h-10 w-10 items-center justify-center rounded-xl border border-white/10 text-white/65 transition-colors hover:border-[var(--brand-primary)] hover:text-[var(--brand-primary)]"
                  aria-label="ویرایش پروفایل"
                >
                  <PenLine className="h-4 w-4" />
                </button>
              </div>

              {errorMessage ? (
                <div className="mb-4 rounded-2xl border border-red-400/30 bg-red-500/10 p-4 text-sm leading-7 text-red-200">
                  {errorMessage}
                </div>
              ) : null}

              {successMessage ? (
                <div className="mb-4 rounded-2xl border border-emerald-400/30 bg-emerald-500/10 p-4 text-sm leading-7 text-emerald-200">
                  {successMessage}
                </div>
              ) : null}

              {isEditing ? (
                <div className="space-y-3">
                  <ProfileInput label="نام" value={form.first_name} onChange={(value) => updateFormField("first_name", value)} />
                  <ProfileInput label="نام خانوادگی" value={form.last_name} onChange={(value) => updateFormField("last_name", value)} />
                  <ProfileInput label="شماره تماس" value={form.phone_number} onChange={(value) => updateFormField("phone_number", value)} ltr />
                  <ProfileInput label="نام شرکت / یوتا" value={form.iota_name} onChange={(value) => updateFormField("iota_name", value)} />
                  <ProfileInput label="آدرس" value={form.address} onChange={(value) => updateFormField("address", value)} />

                  <div className="grid grid-cols-2 gap-3 pt-2">
                    <button
                      type="button"
                      onClick={saveProfile}
                      disabled={isSaving}
                      className="rounded-2xl bg-[var(--brand-primary)] px-4 py-3 text-sm font-semibold text-black transition-opacity disabled:cursor-not-allowed disabled:opacity-55"
                    >
                      {isSaving ? "در حال ذخیره..." : "ذخیره"}
                    </button>
                    <button
                      type="button"
                      onClick={cancelEdit}
                      disabled={isSaving}
                      className="rounded-2xl border border-white/10 bg-black/28 px-4 py-3 text-sm font-semibold text-white/70 transition-colors hover:border-white/25 disabled:cursor-not-allowed disabled:opacity-55"
                    >
                      انصراف
                    </button>
                  </div>
                </div>
              ) : (
                <div className="space-y-3">
                  <InfoRow icon={Mail} label="ایمیل" value={user?.email || "-"} ltr />
                  <InfoRow icon={Phone} label="شماره تماس" value={user?.profile?.phone_number || "ثبت نشده"} ltr />
                  <InfoRow icon={Bot} label="نوع حساب" value={accountType} />
                  <InfoRow icon={ShieldCheck} label="وضعیت" value={user?.is_active ? "تأیید شده" : "غیرفعال"} />
                </div>
              )}
            </div>

            <div className="rounded-[1.6rem] border border-white/10 bg-white/[0.06] p-6 backdrop-blur-2xl">
              <h2 className="mb-5 text-xl font-semibold">وضعیت تکمیل پروفایل</h2>
              <div className="h-3 overflow-hidden rounded-full bg-white/10">
                <div className="h-full rounded-full bg-[var(--brand-primary)]" style={{ width: `${completionPercent}%` }} />
              </div>
              <div className="mt-4 flex items-center justify-between text-sm text-white/58">
                <span>{completionPercent}٪ تکمیل شده</span>
                <span>{completionPercent >= 100 ? "کامل" : "نیازمند تکمیل اطلاعات"}</span>
              </div>
            </div>

            <button
              type="button"
              onClick={logout}
              className="flex w-full items-center justify-center gap-2 rounded-2xl border border-white/10 bg-white/[0.04] px-6 py-4 text-sm font-semibold text-white/68 transition-all duration-300 hover:border-red-400/50 hover:text-red-300"
            >
              <LogOut className="h-5 w-5" />
              خروج از حساب
            </button>
          </motion.aside>

          {/* Main content */}
          <motion.div
            initial={{ opacity: 0, y: 24 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, delay: 0.15 }}
            className="space-y-8"
          >
            <div className="grid gap-5 md:grid-cols-3">
              {quickActions.map((action) => {
                const Icon = action.icon;
                return (
                  <a
                    key={action.title}
                    href={action.href}
                    className="group rounded-[1.5rem] border border-white/10 bg-white/[0.06] p-5 backdrop-blur-2xl transition-all duration-300 hover:-translate-y-1 hover:border-[var(--brand-primary-border)] hover:bg-[var(--brand-primary)]/10"
                  >
                    <span className="mb-5 flex h-12 w-12 items-center justify-center rounded-2xl border border-[var(--brand-primary-border)] bg-[var(--brand-primary)]/10 text-[var(--brand-primary)]">
                      <Icon className="h-6 w-6" />
                    </span>
                    <h3 className="mb-2 text-lg font-semibold">{action.title}</h3>
                    <p className="text-sm leading-7 text-white/58">{action.text}</p>
                    <span className="mt-5 inline-flex items-center gap-2 text-sm font-semibold text-[var(--brand-primary)]">
                      ادامه
                      <ArrowLeft className="h-4 w-4 transition-transform duration-300 group-hover:-translate-x-1" />
                    </span>
                  </a>
                );
              })}
            </div>

            <div className="rounded-[1.6rem] border border-white/10 bg-white/[0.06] p-6 backdrop-blur-2xl md:p-7">
              <div className="mb-6 flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
                <div>
                  <h2 className="text-2xl font-semibold">فعالیت‌های اخیر</h2>
                  <p className="mt-2 text-sm text-white/55">آخرین وضعیت دموها، درخواست‌ها و تعاملات حساب شما</p>
                </div>
                <span className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-black/30 px-4 py-2 text-xs font-semibold text-white/60">
                  <Clock3 className="h-4 w-4 text-[var(--brand-primary)]" />
                  به‌روزرسانی نمونه
                </span>
              </div>

              <div className="space-y-4">
                {activities.map((activity, index) => (
                  <div
                    key={activity.title}
                    className="relative rounded-2xl border border-white/10 bg-black/28 p-5"
                  >
                    <div className="flex gap-4">
                      <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-2xl bg-[var(--brand-primary)]/12 text-[var(--brand-primary)]">
                        {index === 0 ? <Zap className="h-5 w-5" /> : <CheckCircle2 className="h-5 w-5" />}
                      </span>
                      <div>
                        <h3 className="font-semibold text-white">{activity.title}</h3>
                        <p className="mt-2 text-sm leading-7 text-white/58">{activity.text}</p>
                        <p className="mt-3 text-xs text-[var(--brand-primary)]">{activity.time}</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </motion.div>
        </div>
      </section>
    </main>
  );
}

type InfoRowProps = {
  icon: LucideIcon;
  label: string;
  value: string;
  ltr?: boolean;
};

function InfoRow({ icon: Icon, label, value, ltr }: InfoRowProps) {
  return (
    <div className="flex items-center justify-between gap-4 rounded-2xl border border-white/10 bg-black/28 p-4">
      <div className="flex items-center gap-3">
        <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[var(--brand-primary)]/10 text-[var(--brand-primary)]">
          <Icon className="h-5 w-5" />
        </span>
        <span className="text-sm text-white/55">{label}</span>
      </div>
      <span className="text-sm font-semibold text-white/78" dir={ltr ? "ltr" : "rtl"}>
        {value}
      </span>
    </div>
  );
}

type ProfileInputProps = {
  label: string;
  value: string;
  onChange: (value: string) => void;
  ltr?: boolean;
};

function ProfileInput({ label, value, onChange, ltr }: ProfileInputProps) {
  return (
    <label className="block rounded-2xl border border-white/10 bg-black/28 p-4">
      <span className="mb-2 block text-sm text-white/55">{label}</span>
      <input
        value={value}
        onChange={(event) => onChange(event.target.value)}
        dir={ltr ? "ltr" : "rtl"}
        className="w-full rounded-xl border border-white/10 bg-white/[0.04] px-4 py-3 text-sm text-white outline-none transition-colors placeholder:text-white/30 focus:border-[var(--brand-primary-border)]"
      />
    </label>
  );
}
