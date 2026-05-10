export interface Question {
  id: string;
  question: string;
  answer: string;
  difficulty: 'Easy' | 'Medium' | 'Hard';
  tags: string[];
  level: 'basic' | 'advanced';
}

export interface RoadmapSection {
  title: string;
  items: string[];
}

export interface DomainData {
  id: string;
  name: string;
  slug: string;
  icon: string;
  description: string;
  foundation: RoadmapSection;
  advanced: RoadmapSection;
  interviewVault: Question[];
}
