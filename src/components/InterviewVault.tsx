'use client';

import React, { useState, useMemo, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Search, Filter, X } from 'lucide-react';
import { Question } from '@/types/roadmap';
import QuestionCard from './QuestionCard';

interface InterviewVaultProps {
  questions: Question[];
  domainName: string;
}

type DifficultyFilter = 'All' | 'Easy' | 'Medium' | 'Hard';
type LevelFilter = 'All' | 'Basic' | 'Advanced';

export default function InterviewVault({ questions, domainName }: InterviewVaultProps) {
  const [searchQuery, setSearchQuery] = useState('');
  const [debouncedSearchQuery, setDebouncedSearchQuery] = useState('');
  const [activeDifficulty, setActiveDifficulty] = useState<DifficultyFilter>('All');
  const [activeLevel, setActiveLevel] = useState<LevelFilter>('All');
  const [visibleCount, setVisibleCount] = useState(20);

  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedSearchQuery(searchQuery);
    }, 300);
    return () => clearTimeout(handler);
  }, [searchQuery]);

  const filteredQuestions = useMemo(() => {
    return questions.filter(q => {
      const matchesSearch = q.question.toLowerCase().includes(debouncedSearchQuery.toLowerCase()) || 
                           q.tags.some(t => t.toLowerCase().includes(debouncedSearchQuery.toLowerCase()));
      const matchesDifficulty = activeDifficulty === 'All' || q.difficulty === activeDifficulty;
      const matchesLevel = activeLevel === 'All' || q.level === activeLevel.toLowerCase();
      return matchesSearch && matchesDifficulty && matchesLevel;
    });
  }, [questions, debouncedSearchQuery, activeDifficulty, activeLevel]);

  const difficulties: DifficultyFilter[] = ['All', 'Easy', 'Medium', 'Hard'];
  const levels: LevelFilter[] = ['All', 'Basic', 'Advanced'];

  return (
    <section className="mt-20">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12">
        <div className="max-w-xl">
          <h2 className="text-3xl font-bold text-white mb-4">Interview Vault</h2>
          <p className="text-gray-400">
            Search through {questions.length} premium {domainName} questions.
          </p>
        </div>

        <div className="flex flex-col sm:flex-row gap-4 items-center">
          {/* Level Filters */}
          <div className="flex p-1 bg-white/5 rounded-xl border border-white/10">
            {levels.map(lvl => (
              <button
                key={lvl}
                onClick={() => setActiveLevel(lvl)}
                className={`px-4 py-1.5 rounded-lg text-xs font-bold transition-all ${
                  activeLevel === lvl 
                    ? 'bg-neonCyan text-black' 
                    : 'text-gray-400 hover:text-white'
                }`}
              >
                {lvl}
              </button>
            ))}
          </div>

          {/* Difficulty Filters */}
          <div className="flex p-1 bg-white/5 rounded-xl border border-white/10">
            {difficulties.map(diff => (
              <button
                key={diff}
                onClick={() => setActiveDifficulty(diff)}
                className={`px-4 py-1.5 rounded-lg text-xs font-bold transition-all ${
                  activeDifficulty === diff 
                    ? 'bg-neonCyan text-black' 
                    : 'text-gray-400 hover:text-white'
                }`}
              >
                {diff}
              </button>
            ))}
          </div>

          {/* Search Input */}
          <div className="relative group">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-500 group-focus-within:text-neonCyan transition-colors" size={18} />
            <input
              type="text"
              placeholder="Search questions..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="bg-white/5 border border-white/10 rounded-xl pl-12 pr-4 py-3 text-sm text-white focus:outline-none focus:border-neonCyan/50 focus:ring-1 focus:ring-neonCyan/50 w-full sm:w-64 transition-all"
            />
            {searchQuery && (
              <button 
                onClick={() => setSearchQuery('')}
                className="absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 hover:text-white"
              >
                <X size={14} />
              </button>
            )}
          </div>
        </div>
      </div>

      <motion.div 
        layout
        className="grid gap-4"
      >
        <AnimatePresence mode="popLayout">
          {filteredQuestions.length > 0 ? (
            filteredQuestions.slice(0, visibleCount).map((question, idx) => (
              <motion.div
                key={question.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, scale: 0.95 }}
                transition={{ duration: 0.4, delay: idx * 0.05 }}
              >
                <QuestionCard question={question} number={idx + 1} />
              </motion.div>
            ))
          ) : (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="py-20 text-center"
            >
              <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-white/5 mb-4">
                <Filter className="text-gray-600" size={32} />
              </div>
              <h3 className="text-xl font-bold text-gray-400">No questions found</h3>
              <p className="text-gray-600">Try adjusting your filters or search query.</p>
            </motion.div>
          )}
        </AnimatePresence>
      </motion.div>

      {filteredQuestions.length > visibleCount && (
        <div className="flex justify-center mt-8">
          <button
            onClick={() => setVisibleCount(prev => prev + 20)}
            className="px-6 py-3 bg-white/5 hover:bg-white/10 border border-white/10 rounded-xl text-white font-bold transition-all"
          >
            Load More
          </button>
        </div>
      )}
    </section>
  );
}
