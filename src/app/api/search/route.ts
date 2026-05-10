import { NextResponse } from 'next/server';
import roadmapData from '@/data/roadmap-data.json';
import { DomainData, Question } from '@/types/roadmap';

export const dynamic = 'force-dynamic';

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const query = searchParams.get('q');

  if (!query) {
    return NextResponse.json({ domains: [], questions: [] });
  }

  const q = query.toLowerCase();
  const foundDomains: any[] = [];
  const foundQuestions: { domainSlug: string, domainName: string, question: Question }[] = [];

  (roadmapData as DomainData[]).forEach(domain => {
    if (domain.name.toLowerCase().includes(q) || domain.description.toLowerCase().includes(q)) {
      foundDomains.push({
        id: domain.id,
        slug: domain.slug,
        name: domain.name,
        description: domain.description,
        icon: domain.icon
      });
    }
    
    domain.interviewVault.forEach(question => {
      if (question.question.toLowerCase().includes(q) || question.tags.some(t => t.toLowerCase().includes(q))) {
        foundQuestions.push({
          domainSlug: domain.slug,
          domainName: domain.name,
          question
        });
      }
    });
  });

  return NextResponse.json({ 
    domains: foundDomains.slice(0, 3), 
    questions: foundQuestions.slice(0, 5) 
  });
}
