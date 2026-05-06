'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { motion } from 'framer-motion';
import { Brain, Layout, Server, Cloud, Code2, Home, Search } from 'lucide-react';

const navItems = [
  { name: 'Home', href: '/', icon: Home },
  { name: 'AI/ML', href: '/domain/ai-ml', icon: Brain },
  { name: 'Frontend', href: '/domain/frontend', icon: Layout },
  { name: 'Backend', href: '/domain/backend', icon: Server },
  { name: 'AWS Cloud', href: '/domain/aws-cloud', icon: Cloud },
  { name: 'MAANG', href: '/domain/maang', icon: Code2 },
];

export default function Navigation() {
  const pathname = usePathname();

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

        <div className="hidden lg:flex items-center gap-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = pathname === item.href;
            return (
              <Link
                key={item.href}
                href={item.href}
                className={`px-4 py-2 rounded-lg flex items-center gap-2 transition-all duration-300 relative group`}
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

        <div className="flex items-center gap-4">
          <div className="relative group hidden sm:block">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400 group-focus-within:text-neonCyan transition-colors" size={16} />
            <input 
              type="text" 
              placeholder="Search topics..."
              className="bg-white/5 border border-white/10 rounded-full py-2 pl-10 pr-4 text-sm focus:outline-none focus:border-neonCyan/50 focus:bg-white/10 transition-all w-48 focus:w-64"
            />
          </div>
          <button className="lg:hidden p-2 hover:bg-white/5 rounded-lg">
            <Layout size={24} />
          </button>
        </div>
      </div>
    </nav>
  );
}
