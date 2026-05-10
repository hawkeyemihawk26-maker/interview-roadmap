import React from 'react';
import Link from 'next/link';
import roadmapData from '@/data/roadmap-data.json';
import TopicCard from '@/components/TopicCard';
import { DomainData } from '@/types/roadmap';
import { Building, ArrowRight } from 'lucide-react';

export default function Home() {
  const domains = roadmapData as DomainData[];

  return (
    <div className="space-y-20 pb-20">
      {/* Hero Section */}
      <section className="text-center py-20 relative overflow-hidden">
        <div className="relative z-10 space-y-6">
          <div className="inline-block px-4 py-1.5 rounded-full bg-neonCyan/10 border border-neonCyan/20 text-neonCyan text-xs font-bold tracking-widest uppercase animate-pulse">
            Updated for 2026 Engineering Standards
          </div>
          <h1 className="text-6xl md:text-8xl font-black tracking-tighter leading-tight">
            MASTER THE <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-neonCyan via-white to-electricPurple">
              FUTURE OF TECH
            </span>
          </h1>
          <p className="max-w-2xl mx-auto text-gray-400 text-lg md:text-xl leading-relaxed">
            Autonomous Roadmaps & The Ultimate Interview Vault. <br className="hidden md:block" />
            Designed for high-performance engineers entering the Agentic era.
          </p>
          <div className="flex items-center justify-center gap-4 pt-4">
            <a href="#domains" className="px-8 py-4 bg-neonCyan text-background font-bold rounded-2xl hover:scale-105 active:scale-95 transition-all shadow-[0_0_20px_rgba(0,242,255,0.4)] inline-block">
              Start Learning
            </a>
            <a href="#domains" className="px-8 py-4 glass border-white/10 font-bold rounded-2xl hover:bg-white/10 transition-all inline-block">
              View All Topics
            </a>
          </div>
        </div>
      </section>

      {/* Grid Section */}
      <section id="domains">
        <div className="flex items-end justify-between mb-10">
          <div>
            <h2 className="text-3xl font-bold">Select Your Domain</h2>
            <p className="text-gray-500 mt-1">Deep dives into the tech stacks that matter in 2026.</p>
          </div>
          <div className="hidden sm:flex gap-2">
            <div className="w-2 h-2 rounded-full bg-neonCyan" />
            <div className="w-2 h-2 rounded-full bg-white/20" />
            <div className="w-2 h-2 rounded-full bg-white/20" />
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Company Questions Card */}
          <Link href="/company-interview-questions" className="block group">
            <div className="glass-card p-6 rounded-3xl h-full flex flex-col relative overflow-hidden">
              <div className="absolute top-0 right-0 w-32 h-32 bg-neonCyan/5 blur-3xl group-hover:bg-neonCyan/20 transition-all" />
              
              <div className="w-14 h-14 bg-white/5 rounded-2xl flex items-center justify-center mb-6 group-hover:scale-110 group-hover:bg-neonCyan/10 transition-all duration-500">
                <Building size={32} className="text-gray-400 group-hover:text-neonCyan transition-colors" />
              </div>

              <h3 className="text-2xl font-bold mb-2 group-hover:text-neonCyan transition-colors">
                Company Questions
              </h3>
              <p className="text-gray-400 text-sm leading-relaxed mb-6 flex-grow">
                Practice questions asked by top tech companies like Google, Amazon, and more.
              </p>

              <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-widest text-neonCyan opacity-0 group-hover:opacity-100 translate-x-[-10px] group-hover:translate-x-0 transition-all duration-300">
                Explore Questions <ArrowRight size={14} />
              </div>

              <div className="absolute top-6 right-6 text-[10px] font-bold bg-white/5 px-2 py-1 rounded-md border border-white/10 text-gray-500">
                100+ COMPANIES
              </div>
            </div>
          </Link>

          {domains.map((domain, index) => {
            const simplifiedDomain = {
              id: domain.id,
              slug: domain.slug,
              name: domain.name,
              description: domain.description,
              icon: domain.icon,
              vaultCount: domain.interviewVault.length
            };
            return <TopicCard key={domain.id} domain={simplifiedDomain} index={index} />;
          })}
        </div>
      </section>

      {/* Trust Banner / Stats */}
      <section className="glass rounded-[40px] p-12 text-center border-white/5">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
          {[
            { label: 'Domains', value: '5+' },
            { label: 'Questions', value: '500+' },
            { label: '2026 Trends', value: 'Active' },
            { label: 'Uptime', value: '99.9%' }
          ].map((stat, i) => (
            <div key={i} className="space-y-1">
              <div className="text-4xl font-black text-white">{stat.value}</div>
              <div className="text-xs font-bold text-gray-500 uppercase tracking-widest">{stat.label}</div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
