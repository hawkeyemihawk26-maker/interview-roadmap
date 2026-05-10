'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import * as LucideIcons from 'lucide-react';
import companiesData from '@/data/companies.json';

export default function CompanyQuestionsPage() {
  const [search, setSearch] = useState('');

  const filteredCompanies = companiesData.filter((company) =>
    company.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <main className="min-h-screen pt-32 pb-20 px-4 md:px-8 max-w-7xl mx-auto">
      {/* Breadcrumbs */}
      <div className="flex items-center gap-2 text-xs text-gray-500 mb-8 font-medium">
        <Link href="/" className="hover:text-neonCyan transition-colors">DASHBOARD</Link>
        <LucideIcons.ChevronRight size={12} />
        <span className="text-gray-300 uppercase tracking-wider">Company Interview Questions</span>
      </div>

      {/* Hero Section */}
      <section className="mb-12">
        <div className="flex items-center gap-6 mb-6">
          <div className="w-16 h-16 bg-white/5 rounded-2xl flex items-center justify-center border border-white/10 shadow-2xl">
            <LucideIcons.Building2 size={40} className="text-neonCyan" />
          </div>
          <div>
            <h1 className="text-4xl md:text-5xl font-black text-white tracking-tight mb-2">
              Company <span className="text-neonCyan">Interview Questions</span>
            </h1>
            <p className="text-gray-400 text-lg max-w-2xl leading-relaxed">
              Explore interview questions asked by top companies. Prepared from real interview experiences.
            </p>
          </div>
        </div>
      </section>

      {/* Search Bar */}
      <div className="relative mb-12">
        <LucideIcons.Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-500" size={20} />
        <input
          type="text"
          placeholder="Search companies..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="w-full bg-white/5 border border-white/10 rounded-xl py-4 pl-12 pr-4 text-white placeholder-gray-500 focus:outline-none focus:border-neonCyan transition-colors"
        />
      </div>

      {/* Companies Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
        {filteredCompanies.map((company) => (
          <Link
            key={company.slug}
            href={`/company-interview-questions/${company.slug}`}
            className="glass p-6 rounded-xl border border-white/10 hover:border-neonCyan/50 transition-all duration-300 group"
          >
            <div className="flex justify-between items-center">
              <div>
                <h3 className="text-lg font-bold text-white group-hover:text-neonCyan transition-colors">
                  {company.name}
                </h3>
                <p className="text-sm text-gray-500 mt-1">
                  {company.count} Questions
                </p>
              </div>
              <LucideIcons.ArrowRight size={18} className="text-gray-600 group-hover:text-neonCyan group-hover:translate-x-1 transition-all" />
            </div>
          </Link>
        ))}
      </div>

      {filteredCompanies.length === 0 && (
        <div className="text-center text-gray-500 mt-12">
          No companies found matching &quot;{search}&quot;
        </div>
      )}
    </main>
  );
}
