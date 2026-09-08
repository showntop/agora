import type { Metadata } from "next";
import { IBM_Plex_Mono, Source_Serif_4, Syne } from "next/font/google";
import { SiteFooter, SiteHeader } from "@/components/SiteChrome";
import "./globals.css";

const syne = Syne({
  variable: "--font-syne",
  subsets: ["latin"],
  weight: ["600", "700"],
});

const source = Source_Serif_4({
  variable: "--font-source",
  subsets: ["latin"],
  weight: ["400", "600"],
});

const plex = IBM_Plex_Mono({
  variable: "--font-plex",
  subsets: ["latin"],
  weight: ["400", "500"],
});

export const metadata: Metadata = {
  title: "Cohunt — 把想法收成能检查的判断",
  description: "粘贴产品想法和原始材料，得到事实、推断、未知和反证。不宣布值不值得做。",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN">
      <body className={`${syne.variable} ${source.variable} ${plex.variable} antialiased`}>
        <div className="mx-auto flex min-h-screen max-w-6xl flex-col">
          <SiteHeader />
          <main className="flex-1 px-5 py-8 md:px-8">{children}</main>
          <SiteFooter />
        </div>
      </body>
    </html>
  );
}
