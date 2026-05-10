import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import Navigation from "@/components/Navigation";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Roadmap Master 2026 | Developer Interview Vault",
  description: "The ultimate 2026 developer roadmap and interview preparation guide for AI, Frontend, Backend, AWS, and MAANG.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="dark" suppressHydrationWarning>
      <body
        className={`${geistSans.variable} ${geistMono.variable} antialiased bg-background text-foreground min-h-screen pt-24 selection:bg-neonCyan/30`}
      >
        <Navigation />
        <main className="max-w-7xl mx-auto px-6 py-8">
          {children}
        </main>
        
        {/* Background Gradients */}
        <div className="fixed inset-0 -z-10 pointer-events-none">
          <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-neonCyan/10 blur-[120px] rounded-full translate-x-1/2 -translate-y-1/2" />
          <div className="absolute bottom-0 left-0 w-[500px] h-[500px] bg-electricPurple/10 blur-[120px] rounded-full -translate-x-1/2 translate-y-1/2" />
        </div>
      </body>
    </html>
  );
}
