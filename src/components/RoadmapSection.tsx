'use client';

import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { CheckCircle2, Circle, X } from 'lucide-react';
import { RoadmapSection as RoadmapSectionType } from '@/types/roadmap';
import QuestionCard from './QuestionCard';

interface RoadmapSectionProps {
  section: RoadmapSectionType;
  type: 'foundation' | 'advanced';
  index: number;
  vault: any[];
}

export default function RoadmapSection({ section, type, index, vault }: RoadmapSectionProps) {
  const [selectedTopic, setSelectedTopic] = useState<string | null>(null);
  const isFoundation = type === 'foundation';
  const accentColor = isFoundation ? 'text-neonCyan' : 'text-electricPurple';
  const bgColor = isFoundation ? 'bg-neonCyan/10' : 'bg-electricPurple/10';
  const borderColor = isFoundation ? 'border-neonCyan/20' : 'border-electricPurple/20';

  return (
    <>
      <motion.div
        initial={{ opacity: 0, x: isFoundation ? -20 : 20 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ duration: 0.6, delay: index * 0.2 }}
        className="flex-1"
      >
        <div className={`glass-card p-8 rounded-[2rem] border ${borderColor} h-full relative overflow-hidden`}>
          {/* Decorative background glow */}
          <div className={`absolute -top-12 -right-12 w-32 h-32 blur-3xl opacity-20 ${isFoundation ? 'bg-neonCyan' : 'bg-electricPurple'}`} />
          
          <div className="flex items-center gap-4 mb-8">
            <div className={`w-12 h-12 rounded-xl flex items-center justify-center ${bgColor}`}>
              {isFoundation ? (
                <CheckCircle2 className={accentColor} size={24} />
              ) : (
                <Circle className={accentColor} size={24} />
              )}
            </div>
            <div>
              <span className={`text-[10px] font-bold uppercase tracking-[0.2em] ${accentColor} opacity-70`}>
                {isFoundation ? 'Step 01' : 'Step 02'}
              </span>
              <h2 className="text-2xl font-bold text-white">{section.title}</h2>
            </div>
          </div>

          <div className="space-y-4">
            {section.items.map((item, idx) => (
              <motion.div
                key={idx}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: (index * 0.2) + (idx * 0.1) }}
                className="flex items-start gap-4 group cursor-pointer"
                onClick={() => setSelectedTopic(item)}
              >
                <div className="mt-1.5 w-1.5 h-1.5 rounded-full bg-gray-600 group-hover:scale-150 group-hover:bg-neonCyan transition-all duration-300" />
                <span className="text-gray-400 group-hover:text-white transition-colors leading-tight">
                  {item}
                </span>
              </motion.div>
            ))}
          </div>
        </div>
      </motion.div>

      {/* Topic Detail Modal */}
      <AnimatePresence>
        {selectedTopic && (
          <div className="fixed inset-0 bg-black/80 backdrop-blur-md z-50 flex items-center justify-center p-4">
            <motion.div
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.95 }}
              className="bg-spaceBlack border border-gray-800 rounded-3xl max-w-2xl w-full max-h-[80vh] overflow-hidden flex flex-col"
            >
              <div className="p-6 border-b border-gray-800 flex justify-between items-center">
                <div>
                  <span className={`text-[10px] font-bold uppercase tracking-[0.2em] ${accentColor} opacity-70`}>
                    Topic Details
                  </span>
                  <h3 className="text-xl font-bold text-white">{selectedTopic}</h3>
                </div>
                <button 
                  onClick={() => setSelectedTopic(null)}
                  className="w-10 h-10 rounded-full bg-white/5 flex items-center justify-center text-gray-400 hover:text-white hover:bg-white/10 transition-colors"
                >
                  <X size={20} />
                </button>
              </div>
              
              <div className="p-6 overflow-y-auto space-y-6">
                <div>
                  <h4 className="text-sm font-bold uppercase tracking-wider text-gray-500 mb-2">Overview</h4>
                  <p className="text-gray-300 leading-relaxed">
                    Deep dive content for **{selectedTopic}** would go here. 
                    In this version, we are surfacing related questions from the interview vault to help you study this topic in practice.
                  </p>
                </div>

                <div>
                  <h4 className="text-sm font-bold uppercase tracking-wider text-gray-500 mb-3">Related Interview Questions</h4>
                  <div className="space-y-4">
                    {vault && vault
                      .filter(q => 
                        q.question.toLowerCase().includes(selectedTopic.toLowerCase()) ||
                        (q.tags && q.tags.some((t: string) => selectedTopic.toLowerCase().includes(t.toLowerCase())))
                      )
                      .slice(0, 3)
                      .map((q, i) => (
                        <QuestionCard key={i} question={q} />
                      ))}
                    {(!vault || vault.filter(q => 
                        q.question.toLowerCase().includes(selectedTopic.toLowerCase()) ||
                        (q.tags && q.tags.some((t: string) => selectedTopic.toLowerCase().includes(t.toLowerCase())))
                      ).length === 0) && (
                      <div className="text-center py-6 bg-white/5 rounded-xl border border-white/5">
                        <p className="text-gray-500 text-sm">No specific questions found in the vault for this topic yet.</p>
                        <p className="text-gray-600 text-xs mt-1">Try checking the full Interview Vault below.</p>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </>
  );
}
