"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { ArrowRight, CheckCircle2 } from "lucide-react";
import { api } from "@/lib/api";
import { ErrorBanner, LoadingState, PageHeader } from "@/components/ui/Primitives";
import type { LabSummary } from "@/types/neurobridge";

export default function LabsPage() {
  const [labs, setLabs] = useState<LabSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await api.labs();
      setLabs(res.labs);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load laboratories.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  return (
    <div className="space-y-8">
      <PageHeader
        badge="Laboratory Catalog"
        title="Select a Virtual Neuroscience Laboratory"
        subtitle="Each module maps directly to its original Biology for Engineering counterpart and communicates with the stateless FastAPI simulation engine."
      />

      {error && <ErrorBanner message={error} onRetry={load} />}
      {loading ? (
        <LoadingState label="Fetching laboratory catalog…" />
      ) : (
        <div className="grid gap-6 md:grid-cols-2">
          {labs.map((lab) => (
            <div
              key={lab.id}
              className="neuro-card neuro-card-hover flex flex-col justify-between p-6"
              style={{ borderTop: `3px solid ${lab.accent}` }}
            >
              <div>
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                    {lab.category} · {lab.short_title}
                  </span>
                  {lab.endpoint && (
                    <code className="rounded bg-neuro-subtle px-2 py-0.5 font-mono text-[11px] text-neuro-blue">
                      {lab.endpoint}
                    </code>
                  )}
                </div>
                <h2 className="mt-2 text-xl font-extrabold text-neuro-navy">
                  {lab.title}
                </h2>
                <p className="mt-2 text-sm leading-relaxed text-neuro-muted">
                  {lab.description}
                </p>
                <div className="mt-4 space-y-1.5">
                  <div className="text-[11px] font-bold uppercase tracking-wider text-neuro-muted">
                    Learning Objectives
                  </div>
                  {lab.learning_objectives.map((obj) => (
                    <div
                      key={obj}
                      className="flex items-start gap-2 text-xs text-neuro-ink"
                    >
                      <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-neuro-emerald" />
                      <span>{obj}</span>
                    </div>
                  ))}
                </div>
              </div>
              <div className="mt-6">
                <Link href={lab.route} className="neuro-btn-primary">
                  Enter {lab.title}
                  <ArrowRight className="h-4 w-4" />
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
