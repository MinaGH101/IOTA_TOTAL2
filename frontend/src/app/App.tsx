import { useEffect } from "react";
import { BrowserRouter, Route, Routes } from "react-router";
import { Navigation } from "./components/Navigation";
import { Hero } from "./components/Hero";
import { About } from "./components/About";
import AboutUs from "./components/AboutUs";
import { Projects } from "./components/Projects";
import { Services } from "./components/Services";
import { Articles } from "./components/Articles";
import { News } from "./components/News";
import { Contact } from "./components/Contact";
import { Footer } from "./components/Footer";
import { ProjectDetail } from "./components/ProjectDetail";
import { AllArticles } from "./components/AllArticles";
import { ArticleDetail } from "./components/ArticleDetail";
import { AllNews } from "./components/AllNews";
import { NewsDetail } from "./components/NewsDetail";
import { SoftwareDemo } from "./components/SoftwareDemo";
import { AuthPage } from "./components/AuthPage";
import { UserProfile } from "./components/UserProfile";

function HomePage() {
  return (
    <>
      <Navigation />
      <Hero />
      <About />
      <Projects />
      <Services />
      <Articles />
      <News />
      <Contact />
      <Footer />
    </>
  );
}

function AboutUsPage() {
  return (
    <>
      <Navigation />
      <AboutUs />
      <Footer />
    </>
  );
}

function ProjectDetailPage() {
  return (
    <>
      <Navigation />
      <ProjectDetail />
      <Footer />
    </>
  );
}

function AllArticlesPage() {
  return (
    <>
      <Navigation />
      <AllArticles />
      <Footer />
    </>
  );
}

function ArticleDetailPage() {
  return (
    <>
      <Navigation />
      <ArticleDetail />
      <Footer />
    </>
  );
}

function AllNewsPage() {
  return (
    <>
      <Navigation />
      <AllNews />
      <Footer />
    </>
  );
}

function NewsDetailPage() {
  return (
    <>
      <Navigation />
      <NewsDetail />
      <Footer />
    </>
  );
}

function LoginPage() {
  return (
    <>
      <Navigation />
      <AuthPage mode="login" />
      <Footer />
    </>
  );
}

function RegisterPage() {
  return (
    <>
      <Navigation />
      <AuthPage mode="register" />
      <Footer />
    </>
  );
}

function UserProfilePage() {
  return (
    <>
      <Navigation />
      <UserProfile />
      <Footer />
    </>
  );
}

function SoftwareDemoPage() {
  return (
    <>
      <Navigation />
      <SoftwareDemo />
      <Footer />
    </>
  );
}

export default function App() {
  useEffect(() => {
    document.documentElement.lang = "fa";
    document.documentElement.dir = "rtl";
  }, []);

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/about-us" element={<AboutUsPage />} />
        <Route path="/projects/:slug" element={<ProjectDetailPage />} />
        <Route path="/articles" element={<AllArticlesPage />} />
        <Route path="/articles/:slug" element={<ArticleDetailPage />} />
        <Route path="/news" element={<AllNewsPage />} />
        <Route path="/news/:slug" element={<NewsDetailPage />} />
        <Route path="/software-demo" element={<SoftwareDemoPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/profile" element={<UserProfilePage />} />
      </Routes>
    </BrowserRouter>
  );
}