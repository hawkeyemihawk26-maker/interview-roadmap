'use client';

import React, { useEffect, useId, useState } from 'react';

interface MermaidProps {
  chart: string;
}

let mermaidInitialized = false;

async function initMermaid() {
  if (mermaidInitialized) return;
  const mermaid = (await import('mermaid')).default;
  mermaid.initialize({
    startOnLoad: false,
    theme: 'dark',
    securityLevel: 'loose',
    fontFamily: 'Inter, system-ui, sans-serif',
    themeVariables: {
      primaryColor: '#00f2ff',
      primaryTextColor: '#fff',
      primaryBorderColor: '#00f2ff',
      lineColor: '#555',
      secondaryColor: '#7000ff',
      tertiaryColor: '#111',
    },
  });
  mermaidInitialized = true;
}

export default function Mermaid({ chart }: MermaidProps) {
  const [svg, setSvg] = useState<string>('');
  const [error, setError] = useState<string | null>(null);
  const reactId = useId();
  // Create a stable unique ID safe for mermaid (no colons)
  const stableId = `mermaid-${reactId.replace(/:/g, '-')}`;

  useEffect(() => {
    let cancelled = false;

    const renderChart = async () => {
      try {
        await initMermaid();
        const mermaid = (await import('mermaid')).default;
        
        // Use a unique ID for each render call
        const uniqueId = `${stableId}-${Date.now()}`;
        // Clean up the chart string to remove leading whitespace that can break mermaid
        const cleanedChart = chart.trim();
        const { svg: generatedSvg } = await mermaid.render(uniqueId, cleanedChart);
        
        if (!cancelled) {
          setSvg(generatedSvg);
          setError(null);
        }
      } catch (err: any) {
        console.error('Mermaid rendering error:', err);
        if (!cancelled) {
          setError(err?.message || 'Failed to render diagram');
        }
      }
    };

    if (chart) {
      renderChart();
    }

    return () => {
      cancelled = true;
    };
  }, [chart, stableId]);

  if (error) {
    return (
      <div className="p-4 rounded-xl border border-red-500/20 bg-red-500/5 text-red-400 text-xs font-mono my-4">
        ⚠️ Diagram render error: {error}
      </div>
    );
  }

  if (!svg) {
    return (
      <div className="my-6 p-4 bg-black/20 rounded-2xl border border-white/5">
        <div className="h-24 animate-pulse bg-white/5 rounded-xl" />
      </div>
    );
  }

  return (
    <div 
      className="mermaid-chart flex justify-center my-6 overflow-x-auto p-4 bg-black/20 rounded-2xl border border-white/5"
      dangerouslySetInnerHTML={{ __html: svg }} 
    />
  );
}
