import React from 'react';
import { notFound } from 'next/navigation';
import { Metadata } from 'next';
import * as LucideIcons from 'lucide-react';
import Link from 'next/link';
import fs from 'fs';
import path from 'path';
import QuestionsTable from './QuestionsTable';

interface PageProps {
  params: Promise<{ slug: string }>;
}

export async function generateStaticParams() {
  const companiesDir = path.join(process.cwd(), 'src/data/companies');
  try {
    const files = fs.readdirSync(companiesDir);
    return files
      .filter((file) => file.endsWith('.json'))
      .map((file) => ({
        slug: file.replace('.json', ''),
      }));
  } catch (error) {
    console.error('Error reading companies directory:', error);
    return [];
  }
}

async function getCompanyData(slug: string) {
  const filePath = path.join(process.cwd(), 'src/data/companies', `${slug}.json`);
  try {
    if (!fs.existsSync(filePath)) {
      return null;
    }
    const fileContent = fs.readFileSync(filePath, 'utf-8');
    return JSON.parse(fileContent);
  } catch (error) {
    console.error(`Error reading data for company ${slug}:`, error);
    return null;
  }
}

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  const company = await getCompanyData(slug);
  
  if (!company) return { title: 'Company Not Found' };
  
  return {
    title: `${company.name} Interview Questions | Roadmap 2026`,
    description: `Explore top interview questions asked by ${company.name}.`,
  };
}

export default async function CompanyDetailPage({ params }: PageProps) {
  const { slug } = await params;
  const company = await getCompanyData(slug);

  if (!company) {
    notFound();
  }

  return (
    <main className="min-h-screen pt-32 pb-20 px-4 md:px-8 max-w-7xl mx-auto">
      {/* Breadcrumbs */}
      <div className="flex items-center gap-2 text-xs text-gray-500 mb-8 font-medium">
        <Link href="/" className="hover:text-neonCyan transition-colors">DASHBOARD</Link>
        <LucideIcons.ChevronRight size={12} />
        <Link href="/company-interview-questions" className="hover:text-neonCyan transition-colors">COMPANIES</Link>
        <LucideIcons.ChevronRight size={12} />
        <span className="text-gray-300 uppercase tracking-wider">{company.name}</span>
      </div>

      {/* Hero Section */}
      <section className="mb-12">
        <div className="flex items-center gap-6 mb-6">
          <div className="w-16 h-16 bg-white/5 rounded-2xl flex items-center justify-center border border-white/10 shadow-2xl">
            <LucideIcons.Building2 size={40} className="text-neonCyan" />
          </div>
          <div>
            <h1 className="text-4xl md:text-5xl font-black text-white tracking-tight mb-2">
              {company.name} <span className="text-neonCyan">Questions</span>
            </h1>
            <p className="text-gray-400 text-lg max-w-2xl leading-relaxed">
              Top {company.questions.length} questions asked in {company.name} interviews.
            </p>
          </div>
        </div>
      </section>

      {/* Questions Table */}
      <QuestionsTable questions={company.questions} />
    </main>
  );
}
