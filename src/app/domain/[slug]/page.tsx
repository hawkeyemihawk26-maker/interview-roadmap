import React from 'react';
import { notFound } from 'next/navigation';
import { Metadata } from 'next';
import * as LucideIcons from 'lucide-react';
import { DomainData } from '@/types/roadmap';
import roadmapData from '@/data/roadmap-data.json';
import RoadmapSection from '@/components/RoadmapSection';
import InterviewVault from '@/components/InterviewVault';
import Link from 'next/link';

interface PageProps {
  params: Promise<{ slug: string }>;
}

export async function generateStaticParams() {
  return (roadmapData as DomainData[]).map((domain) => ({
    slug: domain.slug,
  }));
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  const domain = (roadmapData as DomainData[]).find((d) => d.slug === slug);
  
  if (!domain) return { title: 'Domain Not Found' };
  
  return {
    title: `${domain.name} | Roadmap 2026`,
    description: domain.description,
  };
}

export default async function DomainPage({ params }: PageProps) {
  const { slug } = await params;
  const domain = (roadmapData as DomainData[]).find((d) => d.slug === slug);

  if (!domain) {
    notFound();
  }

  const Icon = (LucideIcons as any)[domain.icon] || LucideIcons.HelpCircle;

  return (
    <main className="min-h-screen pt-32 pb-20 px-4 md:px-8 max-w-7xl mx-auto">
      {/* Breadcrumbs */}
      <div className="flex items-center gap-2 text-xs text-gray-500 mb-8 font-medium">
        <Link href="/" className="hover:text-neonCyan transition-colors">DASHBOARD</Link>
        <LucideIcons.ChevronRight size={12} />
        <span className="text-gray-300 uppercase tracking-wider">{domain.name}</span>
      </div>

      {/* Hero Section */}
      <section className="mb-16">
        <div className="flex items-center gap-6 mb-6">
          <div className="w-16 h-16 bg-white/5 rounded-2xl flex items-center justify-center border border-white/10 shadow-2xl">
            <Icon size={40} className="text-neonCyan" />
          </div>
          <div>
            <h1 className="text-4xl md:text-5xl font-black text-white tracking-tight mb-2">
              {domain.name} <span className="text-neonCyan">2026</span>
            </h1>
            <p className="text-gray-400 text-lg max-w-2xl leading-relaxed">
              {domain.description}
            </p>
          </div>
        </div>
      </section>

      {/* Roadmap Grid */}
      <section className="mb-20">
        <div className="flex flex-col lg:flex-row gap-8">
          <RoadmapSection 
            section={domain.foundation} 
            type="foundation" 
            index={0} 
            vault={domain.interviewVault}
          />
          <RoadmapSection 
            section={domain.advanced} 
            type="advanced" 
            index={1} 
            vault={domain.interviewVault}
          />
        </div>
      </section>

      {/* Interview Vault */}
      <div id="vault">
        <InterviewVault 
          questions={domain.interviewVault} 
          domainName={domain.name} 
        />
      </div>
    </main>
  );
}
