'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { motion } from 'framer-motion';
import { Brain, Layout, Server, Cloud, Code2, Home, Search, ChevronRight, ChevronLeft, Shield, Smartphone, Building } from 'lucide-react';

import GlobalSearch from './GlobalSearch';

// NOTE: When adding a new domain to roadmap-data.json, also add it here to appear in the navigation bar.
const navItems = [
  { name: 'Home', href: '/', icon: Home },
  { name: 'Company Qs', href: '/company-interview-questions', icon: Building },
  { name: 'AI/ML', href: '/domain/ai-ml', icon: Brain },
  { name: 'Frontend', href: '/domain/frontend', icon: Layout },
  { name: 'Backend', href: '/domain/backend', icon: Server },
  { name: 'AWS Cloud', href: '/domain/aws-cloud', icon: Cloud },
  { name: 'MAANG', href: '/domain/maang', icon: Code2 },
  { name: 'Full Stack', href: '/domain/full-stack-foundations', icon: Code2 },
  { name: 'DSA', href: '/domain/dsa', icon: Brain },
  { name: 'System Design', href: '/domain/system-design', icon: Layout },
  { name: 'Data Eng', href: '/domain/data-engineering', icon: Server },
  { name: 'DevOps', href: '/domain/devops', icon: Cloud },
  { name: 'Cybersecurity', href: '/domain/cybersecurity-devsecops', icon: Shield },
  { name: 'Mobile Dev', href: '/domain/mobile-app-development', icon: Smartphone },
  { name: 'Web3', href: '/domain/web3-blockchain', icon: Code2 },
];

export default function Navigation() {
  const pathname = usePathname();
  const scrollRef = React.useRef<HTMLDivElement>(null);

  const scrollLeft = () => {
    if (scrollRef.current) {
      scrollRef.current.scrollBy({ left: -150, behavior: 'smooth' });
    }
  };

  const scrollRight = () => {
    if (scrollRef.current) {
      scrollRef.current.scrollBy({ left: 150, behavior: 'smooth' });
    }
  };

  return (
    <nav className="fixed top-0 left-0 right-0 z-50 px-6 py-4">
      <div className="max-w-7xl mx-auto flex items-center justify-between glass px-6 py-3 rounded-2xl">
        <Link href="/" className="flex items-center gap-2 group">
          <div className="w-10 h-10 bg-gradient-to-br from-neonCyan to-electricPurple rounded-xl flex items-center justify-center text-background font-bold text-xl group-hover:scale-110 transition-transform">
            26
          </div>
          <span className="text-xl font-bold tracking-tighter hidden sm:block">
            ROADMAP<span className="text-neonCyan">MASTER</span>
          </span>
        </Link>

        <div className="hidden lg:flex items-center gap-1 max-w-[60%]">
          <button onClick={scrollLeft} className="p-2 hover:bg-white/5 rounded-lg flex-shrink-0">
            <ChevronLeft size={18} />
          </button>
          <div ref={scrollRef} className="flex items-center gap-1 overflow-x-auto flex-nowrap" style={{ scrollbarWidth: 'none', msOverflowStyle: 'none' }}>
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={`px-4 py-2 rounded-lg flex items-center gap-2 transition-all duration-300 relative group flex-shrink-0`}
                >
                  {isActive && (
                    <motion.div
                      layoutId="nav-bg"
                      className="absolute inset-0 bg-white/10 rounded-lg"
                      transition={{ type: 'spring', bounce: 0.2, duration: 0.6 }}
                    />
                  )}
                  <Icon size={18} className={isActive ? 'text-neonCyan' : 'group-hover:text-neonCyan'} />
                  <span className={`text-sm font-medium ${isActive ? 'text-white' : 'text-gray-400 group-hover:text-white'}`}>
                    {item.name}
                  </span>
                </Link>
              );
            })}
          </div>
          <button onClick={scrollRight} className="p-2 hover:bg-white/5 rounded-lg flex-shrink-0">
            <ChevronRight size={18} />
          </button>
        </div>

        <div className="flex items-center gap-4">
          <GlobalSearch />
          <button className="lg:hidden p-2 hover:bg-white/5 rounded-lg">
            <Layout size={24} />
          </button>
        </div>
      </div>
    </nav>
  );
}
