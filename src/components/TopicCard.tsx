'use client';

import React from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import * as LucideIcons from 'lucide-react';
interface SimplifiedDomain {
  id: string;
  slug: string;
  name: string;
  description: string;
  icon: string;
  vaultCount: number;
}

interface TopicCardProps {
  domain: SimplifiedDomain;
  index: number;
}

export default function TopicCard({ domain, index }: TopicCardProps) {
  const Icon = (LucideIcons as any)[domain.icon] || LucideIcons.HelpCircle;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: index * 0.1 }}
    >
      <Link href={`/domain/${domain.slug}`} className="block group">
        <div className="glass-card p-6 rounded-3xl h-full flex flex-col relative overflow-hidden">
          {/* Accent Glow */}
          <div className="absolute top-0 right-0 w-32 h-32 bg-neonCyan/5 blur-3xl group-hover:bg-neonCyan/20 transition-all" />
          
          <div className="w-14 h-14 bg-white/5 rounded-2xl flex items-center justify-center mb-6 group-hover:scale-110 group-hover:bg-neonCyan/10 transition-all duration-500">
            <Icon size={32} className="text-gray-400 group-hover:text-neonCyan transition-colors" />
          </div>

          <h3 className="text-2xl font-bold mb-2 group-hover:text-neonCyan transition-colors">
            {domain.name}
          </h3>
          <p className="text-gray-400 text-sm leading-relaxed mb-6 flex-grow">
            {domain.description}
          </p>

          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-widest text-neonCyan opacity-0 group-hover:opacity-100 translate-x-[-10px] group-hover:translate-x-0 transition-all duration-300">
            Explore Roadmap <LucideIcons.ArrowRight size={14} />
          </div>

          {/* Foundation count badge */}
          <div className="absolute top-6 right-6 text-[10px] font-bold bg-white/5 px-2 py-1 rounded-md border border-white/10 text-gray-500">
            {domain.vaultCount} QUESTIONS
          </div>
        </div>
      </Link>
    </motion.div>
  );
}
