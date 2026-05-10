'use client';

import React, { useState } from 'react';
import * as LucideIcons from 'lucide-react';

interface Question {
  difficulty: string;
  title: string;
  frequency: string;
  acceptance: string;
  link: string;
  topics: string;
}

interface Props {
  questions: Question[];
}

export default function QuestionsTable({ questions }: Props) {
  const [search, setSearch] = useState('');
  const [difficultyFilter, setDifficultyFilter] = useState<string | null>(null);

  const filteredQuestions = questions.filter((q) => {
    const matchesSearch = q.title.toLowerCase().includes(search.toLowerCase()) ||
                         q.topics.toLowerCase().includes(search.toLowerCase());
    const matchesDifficulty = difficultyFilter ? q.difficulty.toUpperCase() === difficultyFilter : true;
    return matchesSearch && matchesDifficulty;
  });

  const getDifficultyColor = (difficulty: string) => {
    switch (difficulty.toUpperCase()) {
      case 'EASY':
        return 'text-green-400 bg-green-400/10';
      case 'MEDIUM':
        return 'text-yellow-400 bg-yellow-400/10';
      case 'HARD':
        return 'text-red-400 bg-red-400/10';
      default:
        return 'text-gray-400 bg-gray-400/10';
    }
  };

  return (
    <div>
      {/* Filters */}
      <div className="flex flex-col md:flex-row gap-4 mb-8">
        <div className="relative flex-1">
          <LucideIcons.Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-500" size={18} />
          <input
            type="text"
            placeholder="Search questions or topics..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full bg-white/5 border border-white/10 rounded-lg py-3 pl-12 pr-4 text-white placeholder-gray-500 focus:outline-none focus:border-neonCyan transition-colors"
          />
        </div>
        
        <div className="flex gap-2">
          {['EASY', 'MEDIUM', 'HARD'].map((diff) => (
            <button
              key={diff}
              onClick={() => setDifficultyFilter(difficultyFilter === diff ? null : diff)}
              className={`px-4 py-2 rounded-lg border text-sm font-medium transition-colors ${
                difficultyFilter === diff
                  ? 'border-neonCyan text-neonCyan bg-neonCyan/10'
                  : 'border-white/10 text-gray-400 hover:border-white/20 hover:text-white'
              }`}
            >
              {diff}
            </button>
          ))}
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto rounded-xl border border-white/10 bg-white/5">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="border-b border-white/10 text-xs uppercase tracking-wider text-gray-500">
              <th className="py-4 px-6 font-semibold">Title</th>
              <th className="py-4 px-6 font-semibold">Difficulty</th>
              <th className="py-4 px-6 font-semibold">Acceptance</th>
              <th className="py-4 px-6 font-semibold">Frequency</th>
              <th className="py-4 px-6 font-semibold">Topics</th>
            </tr>
          </thead>
          <tbody>
            {filteredQuestions.map((q, index) => (
              <tr 
                key={index} 
                className="border-b border-white/5 hover:bg-white/[0.02] transition-colors"
              >
                <td className="py-4 px-6">
                  <a 
                    href={q.link} 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="text-white hover:text-neonCyan font-medium transition-colors flex items-center gap-2"
                  >
                    {q.title}
                    <LucideIcons.ExternalLink size={14} className="text-gray-600" />
                  </a>
                </td>
                <td className="py-4 px-6">
                  <span className={`text-xs font-bold px-2.5 py-1 rounded-full uppercase ${getDifficultyColor(q.difficulty)}`}>
                    {q.difficulty}
                  </span>
                </td>
                <td className="py-4 px-6 text-gray-300 text-sm">
                  {(parseFloat(q.acceptance) * 100).toFixed(1)}%
                </td>
                <td className="py-4 px-6 text-gray-300 text-sm">
                  {parseFloat(q.frequency).toFixed(1)}%
                </td>
                <td className="py-4 px-6">
                  <div className="flex flex-wrap gap-1">
                    {q.topics.split(',').map((topic, i) => (
                      <span 
                        key={i} 
                        className="text-xs bg-white/5 text-gray-400 px-2 py-0.5 rounded-md"
                      >
                        {topic.trim()}
                      </span>
                    ))}
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>

        {filteredQuestions.length === 0 && (
          <div className="text-center text-gray-500 py-12">
            No questions found matching your criteria.
          </div>
        )}
      </div>
    </div>
  );
}
