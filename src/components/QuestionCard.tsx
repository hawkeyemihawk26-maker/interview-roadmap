'use client';

import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronDown, Sparkles } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import Mermaid from './Mermaid';
import { Question } from '@/types/roadmap';

interface QuestionCardProps {
  question: Question;
  number?: number;
}

export default function QuestionCard({ question, number }: QuestionCardProps) {
  const [isOpen, setIsOpen] = useState(false);

  const difficultyColors = {
    Easy: 'bg-green-500/10 text-green-500 border-green-500/20',
    Medium: 'bg-yellow-500/10 text-yellow-500 border-yellow-500/20',
    Hard: 'bg-red-500/10 text-red-500 border-red-500/20',
  };

  return (
    <motion.div
      layout
      className="glass-card rounded-2xl border border-white/5 overflow-hidden"
    >
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="w-full p-6 text-left flex items-start justify-between gap-4 group"
      >
        <div className="flex-1">
          <div className="flex items-center gap-3 mb-3">
            <span className={`text-[10px] font-black uppercase tracking-widest px-2 py-0.5 rounded border ${difficultyColors[question.difficulty]}`}>
              {question.difficulty}
            </span>
            <span className={`text-[10px] font-black uppercase tracking-widest px-2 py-0.5 rounded border ${question.level === 'advanced' ? 'border-purple-500/20 text-purple-500 bg-purple-500/10' : 'border-blue-500/20 text-blue-500 bg-blue-500/10'}`}>
              {question.level}
            </span>
            {question.tags.map(tag => (
              <span key={tag} className="text-[10px] text-gray-500 font-bold uppercase tracking-widest">
                #{tag}
              </span>
            ))}
          </div>
          <h3 className="text-lg font-bold text-gray-200 group-hover:text-neonCyan transition-colors leading-tight">
            {number && <span className="text-neonCyan mr-2">{String(number).padStart(2, '0')}.</span>}
            {question.question}
          </h3>
        </div>
        <div className={`mt-1 transition-transform duration-300 ${isOpen ? 'rotate-180 text-neonCyan' : 'text-gray-600'}`}>
          <ChevronDown size={24} />
        </div>
      </button>

      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.3, ease: 'easeInOut' }}
          >
            <div className="px-6 pb-6 pt-2 border-t border-white/5 bg-white/[0.01]">
              <div className="flex items-center gap-2 mb-4 text-neonCyan">
                <Sparkles size={16} />
                <span className="text-[10px] font-black uppercase tracking-[0.2em]">Solution Deep-Dive</span>
              </div>
              
              <div className="prose prose-invert prose-sm max-w-none">
                <ReactMarkdown 
                  remarkPlugins={[remarkGfm]}
                  components={{
                    // Unwrap <pre> so code blocks don't nest inside <p>
                    pre({ children }) {
                      return <>{children}</>;
                    },
                    code({ node, inline, className, children, ...props }: any) {
                      const match = /language-(\w+)/.exec(className || '');
                      const language = match ? match[1] : '';
                      
                      // Mermaid diagrams
                      if (!inline && language === 'mermaid') {
                        return <Mermaid chart={String(children).replace(/\n$/, '')} />;
                      }
                      
                      // Block code
                      if (!inline) {
                        return (
                          <div className="relative group my-4">
                            {language && (
                              <div className="absolute top-2 right-3 text-[9px] uppercase tracking-widest text-gray-600 font-bold">
                                {language}
                              </div>
                            )}
                            <pre className="p-4 rounded-xl bg-black/40 border border-white/5 overflow-x-auto font-mono text-xs leading-relaxed">
                              <code className={className} {...props}>
                                {children}
                              </code>
                            </pre>
                          </div>
                        );
                      }
                      
                      // Inline code
                      return (
                        <code className="px-1.5 py-0.5 rounded bg-white/10 text-neonCyan font-mono text-xs" {...props}>
                          {children}
                        </code>
                      );
                    },
                    // Use <div> instead of <p> to prevent hydration errors from block children
                    p({ children }) {
                      return <div className="text-gray-400 leading-relaxed mb-4">{children}</div>;
                    },
                    ul({ children }) {
                      return <ul className="list-disc list-inside text-gray-400 space-y-2 mb-4">{children}</ul>;
                    },
                    ol({ children }) {
                      return <ol className="list-decimal list-inside text-gray-400 space-y-2 mb-4">{children}</ol>;
                    },
                    li({ children }) {
                      return <li className="text-gray-400">{children}</li>;
                    },
                    h2({ children }) {
                      return <h2 className="text-white font-bold text-lg mb-3 mt-6">{children}</h2>;
                    },
                    h3({ children }) {
                      return <h3 className="text-white font-bold text-base mb-3 mt-6">{children}</h3>;
                    },
                    h4({ children }) {
                      return <h4 className="text-white font-bold text-sm mb-2 mt-4">{children}</h4>;
                    },
                    strong({ children }) {
                      return <strong className="text-gray-200 font-bold">{children}</strong>;
                    },
                    em({ children }) {
                      return <em className="text-gray-300 italic">{children}</em>;
                    },
                    blockquote({ children }) {
                      return (
                        <blockquote className="border-l-2 border-neonCyan/40 pl-4 my-4 text-gray-400 italic">
                          {children}
                        </blockquote>
                      );
                    },
                    table({ children }) {
                      return (
                        <div className="overflow-x-auto mb-4 rounded-xl border border-white/5">
                          <table className="w-full text-sm border-collapse">{children}</table>
                        </div>
                      );
                    },
                    thead({ children }) {
                      return <thead className="bg-white/[0.03] border-b border-white/10">{children}</thead>;
                    },
                    tbody({ children }) {
                      return <tbody>{children}</tbody>;
                    },
                    tr({ children }) {
                      return <tr className="border-b border-white/5 last:border-0">{children}</tr>;
                    },
                    th({ children }) {
                      return <th className="text-left text-gray-300 font-bold p-3 text-xs">{children}</th>;
                    },
                    td({ children }) {
                      return <td className="text-gray-400 p-3 text-xs">{children}</td>;
                    },
                    hr() {
                      return <hr className="border-white/5 my-6" />;
                    },
                    a({ children, href }) {
                      return (
                        <a href={href} target="_blank" rel="noopener noreferrer" className="text-neonCyan hover:underline">
                          {children}
                        </a>
                      );
                    },
                  }}
                >
                  {question.answer.replace(/\\n/g, '\n')}
                </ReactMarkdown>
              </div>
              
              <div className="mt-8 flex justify-end">
                <button className="text-[10px] font-bold text-gray-600 hover:text-white transition-colors flex items-center gap-1">
                  WAS THIS HELPFUL? 
                  <span className="flex gap-2 ml-2">
                    <span className="px-2 py-1 rounded border border-white/10 hover:border-neonCyan transition-all cursor-pointer">YES</span>
                    <span className="px-2 py-1 rounded border border-white/10 hover:border-red-500 transition-all cursor-pointer">NO</span>
                  </span>
                </button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}
