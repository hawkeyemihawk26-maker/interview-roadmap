'use client';

import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Search, X, ArrowRight, Brain, Layout, Server, Cloud, Code2 } from 'lucide-react';
import Link from 'next/link';
import { DomainData, Question } from '@/types/roadmap';

const iconMap: any = {
  Brain: Brain,
  Layout: Layout,
  Server: Server,
  Cloud: Cloud,
  Code2: Code2
};

export default function GlobalSearch() {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState('');
  const [results, setResults] = useState<{ domains: DomainData[], questions: { domainSlug: string, domainName: string, question: Question }[] }>({ domains: [], questions: [] });
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        setIsOpen(true);
      }
      if (e.key === 'Escape') {
        setIsOpen(false);
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  useEffect(() => {
    if (isOpen && inputRef.current) {
      inputRef.current.focus();
    }
  }, [isOpen]);

  useEffect(() => {
    if (!query.trim()) {
      setResults({ domains: [], questions: [] });
      return;
    }

    const fetchResults = async () => {
      try {
        const res = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
        const data = await res.json();
        setResults(data);
      } catch (error) {
        console.error('Search failed:', error);
      }
    };

    const debounceTimer = setTimeout(fetchResults, 300);
    return () => clearTimeout(debounceTimer);
  }, [query]);

  return (
    <>
      {/* Search Trigger (Button in Nav) */}
      <div className="relative group hidden sm:block">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400 group-focus-within:text-neonCyan transition-colors" size={16} />
        <button 
          onClick={() => setIsOpen(true)}
          className="bg-white/5 border border-white/10 rounded-full py-2 pl-10 pr-4 text-sm text-gray-400 w-48 text-left hover:bg-white/10 transition-all flex items-center justify-between"
        >
          <span>Search...</span>
          <span className="text-[10px] bg-white/10 px-1.5 py-0.5 rounded border border-white/10">⌘K</span>
        </button>
      </div>

      <AnimatePresence>
        {isOpen && (
          <div className="fixed inset-0 z-[100] flex items-start justify-center pt-20 px-4 sm:pt-32">
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setIsOpen(false)}
              className="fixed inset-0 bg-black/80 backdrop-blur-sm"
            />
            
            <motion.div
              initial={{ opacity: 0, scale: 0.95, y: -20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.95, y: -20 }}
              className="relative w-full max-w-2xl bg-[#0a0a0a] border border-white/10 rounded-3xl shadow-2xl overflow-hidden"
            >
              <div className="p-4 border-b border-white/5 flex items-center gap-4">
                <Search className="text-neonCyan" size={20} />
                <input
                  ref={inputRef}
                  type="text"
                  placeholder="Search domains, roadmaps, or interview questions..."
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  className="bg-transparent border-none outline-none text-white w-full py-2 text-lg"
                />
                <button 
                  onClick={() => setIsOpen(false)}
                  className="p-2 hover:bg-white/5 rounded-xl text-gray-500 transition-colors"
                >
                  <X size={20} />
                </button>
              </div>

              <div className="max-h-[60vh] overflow-y-auto p-4 custom-scrollbar">
                {query.trim() === '' ? (
                  <div className="py-12 text-center">
                    <p className="text-gray-500 text-sm">Start typing to search across the 2026 Roadmap ecosystem.</p>
                  </div>
                ) : (results.domains.length === 0 && results.questions.length === 0) ? (
                  <div className="py-12 text-center">
                    <p className="text-gray-500 text-sm">No results found for &quot;{query}&quot;</p>
                  </div>
                ) : (
                  <div className="space-y-8">
                    {results.domains.length > 0 && (
                      <div>
                        <h3 className="text-[10px] font-black text-gray-500 uppercase tracking-widest mb-4 ml-2">Domains</h3>
                        <div className="space-y-2">
                          {results.domains.map(domain => {
                            const Icon = iconMap[domain.icon] || Brain;
                            return (
                              <Link 
                                key={domain.id} 
                                href={`/domain/${domain.slug}`}
                                onClick={() => setIsOpen(false)}
                                className="flex items-center gap-4 p-3 rounded-2xl hover:bg-white/5 border border-transparent hover:border-white/5 transition-all group"
                              >
                                <div className="w-10 h-10 rounded-xl bg-white/5 flex items-center justify-center group-hover:bg-neonCyan/10 transition-colors">
                                  <Icon size={20} className="text-gray-400 group-hover:text-neonCyan transition-colors" />
                                </div>
                                <div className="flex-1">
                                  <div className="text-white font-bold text-sm">{domain.name}</div>
                                  <div className="text-gray-500 text-xs line-clamp-1">{domain.description}</div>
                                </div>
                                <ArrowRight size={14} className="text-gray-700 group-hover:text-neonCyan transition-all opacity-0 group-hover:opacity-100 group-hover:translate-x-1" />
                              </Link>
                            );
                          })}
                        </div>
                      </div>
                    )}

                    {results.questions.length > 0 && (
                      <div>
                        <h3 className="text-[10px] font-black text-gray-500 uppercase tracking-widest mb-4 ml-2">Interview Questions</h3>
                        <div className="space-y-2">
                          {results.questions.map((res, idx) => (
                            <Link 
                              key={idx} 
                              href={`/domain/${res.domainSlug}#vault`}
                              onClick={() => setIsOpen(false)}
                              className="block p-4 rounded-2xl hover:bg-white/5 border border-transparent hover:border-white/5 transition-all group"
                            >
                              <div className="flex items-center gap-2 mb-2">
                                <span className="text-[10px] font-bold text-neonCyan/60">{res.domainName}</span>
                                <span className="w-1 h-1 rounded-full bg-gray-800" />
                                <span className="text-[10px] text-gray-500">{res.question.difficulty}</span>
                              </div>
                              <div className="text-gray-200 text-sm font-medium group-hover:text-white transition-colors">
                                {res.question.question}
                              </div>
                            </Link>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </div>

              <div className="p-4 border-t border-white/5 bg-white/[0.01] flex items-center justify-between">
                <div className="flex gap-4">
                  <div className="flex items-center gap-1.5 text-[10px] text-gray-500">
                    <span className="bg-white/10 px-1 py-0.5 rounded border border-white/10">ESC</span>
                    <span>to close</span>
                  </div>
                  <div className="flex items-center gap-1.5 text-[10px] text-gray-500">
                    <span className="bg-white/10 px-1 py-0.5 rounded border border-white/10">ENTER</span>
                    <span>to select</span>
                  </div>
                </div>
                <div className="text-[10px] font-bold text-neonCyan/40">ROADMAP MASTER v2026</div>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </>
  );
}
