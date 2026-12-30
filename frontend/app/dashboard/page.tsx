"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { motion } from "framer-motion";
import {
  Activity,
  ArrowRight,
  BarChart3,
  Brain,
  CheckCircle2,
  Cpu,
  FlaskConical,
  Server,
  Timer,
  Zap,
} from "lucide-react";
import { api, API_BASE_URL } from "@/lib/api";
import { useMissionProgress, useSessionRuns } from "@/hooks/useSessionStore";
import {
  ErrorBanner,
  LoadingState,
  MetricCard,
  PageHeader,
} from "@/components/ui/Primitives";
import type { HealthResponse, LabSummary, ResultsResponse } from "@/types/neurobridge";

const LAB_ICONS: Record<string, typeof Brain> = {
  "neuron-explorer": Brain,
  "action-potential": Zap,
  "refractory-period": Timer,
  "artificial-neuron": Cpu,
  "experiment-studio": FlaskConical,
  "results-dashboard": BarChart3,
};

export default function DashboardPage() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [labs, setLabs] = useState<LabSummary[]>([]);
  const [benchmarks, setBenchmarks] = useState<ResultsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const { runs } = useSessionRuns();
  const { completedCount } = useMissionProgress();

  const loadOverview = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const [h, l, b] = await Promise.all([api.health(), api.labs(), api.results()]);
      setHealth(h);
      setLabs(l.labs);
      setBenchmarks(b);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load dashboard data.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadOverview();
  }, [loadOverview]);

  const sessionSpikes = runs.reduce((acc, r) => acc + r.trace.metrics.spike_count, 0);
  const avgRate =
    runs.length > 0
      ? runs.reduce((acc, r) => acc + r.trace.metrics.firing_rate_hz, 0) / runs.length
      : benchmarks?.average_firing_rate_hz ?? 0;

  return (
    <div className="space-y-8">
      <PageHeader
        badge="Overview Dashboard"
        title="NeuroBridge AI Control Center"
        subtitle="Monitor simulation engine health, track your experimental session telemetry, and launch any of the six virtual neuroscience laboratories."
        actions={
          <Link href="/labs/action-potential" className="neuro-btn-primary">
            Open Action Potential Lab
            <ArrowRight className="h-4 w-4" />
          </Link>
        }
      />

      {/* Backend status strip */}
      <div className="neuro-card flex flex-wrap items-center justify-between gap-4 px-5 py-3.5 text-xs">
        <div className="flex flex-wrap items-center gap-4">
          <span className="flex items-center gap-2 font-semibold text-neuro-navy">
            <Server className="h-4 w-4 text-neuro-blue" />
            API Endpoint:
            <code className="rounded bg-neuro-subtle px-1.5 py-0.5 font-mono text-[11px] text-neuro-blue">
              {API_BASE_URL}
            </code>
          </span>
          {health && (
            <>
              <span className="flex items-center gap-1.5 font-semibold text-neuro-emerald">
                <CheckCircle2 className="h-4 w-4" />
                Online ({health.runtime})
              </span>
              <span className="text-neuro-muted">
                Engine: <strong className="text-neuro-ink">{health.simulation_engine}</strong>
              </span>
            </>
          )}
        </div>
        <span className="flex items-center gap-1.5 font-semibold text-neuro-muted">
          <Activity className="h-3.5 w-3.5 text-neuro-violet" />
          Stateless Edge Ready
        </span>
      </div>

      {error && <ErrorBanner message={error} onRetry={loadOverview} />}

      {/* KPI Metrics */}
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <MetricCard
          label="Session Simulations"
          value={runs.length}
          subtext={`${benchmarks?.total_runs ?? 0} server benchmarks available`}
          accent="text-neuro-blue"
        />
        <MetricCard
          label="Action Potentials"
          value={runs.length > 0 ? sessionSpikes : benchmarks?.total_spikes ?? 0}
          subtext={runs.length > 0 ? "Cumulative session spikes" : "Across baseline presets"}
          accent="text-neuro-amber"
        />
        <MetricCard
          label="Studio Missions"
          value={`${completedCount} / 4`}
          subtext="Verified in browser session"
          accent="text-neuro-emerald"
        />
        <MetricCard
          label="Average Firing Rate"
          value={`${avgRate.toFixed(1)} Hz`}
          subtext={runs.length > 0 ? "Mean across session runs" : "Mean across presets"}
          accent="text-neuro-violet"
        />
      </div>

      {/* Labs Grid */}
      <section>
        <div className="mb-4 flex items-center justify-between">
          <h2 className="text-xl font-extrabold tracking-tight text-neuro-navy">
            Laboratory Modules
          </h2>
          <Link href="/labs" className="text-sm font-semibold text-neuro-blue hover:underline">
            View detailed catalog →
          </Link>
        </div>

        {loading ? (
          <LoadingState label="Connecting to NeuroBridge AI API…" />
        ) : (
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
            {labs.map((lab, idx) => {
              const Icon = LAB_ICONS[lab.id] || Zap;
              return (
                <motion.div
                  key={lab.id}
                  initial={{ opacity: 0, y: 12 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.3, delay: idx * 0.04 }}
                  className="neuro-card neuro-card-hover flex flex-col justify-between p-6"
                >
                  <div>
                    <div className="flex items-center justify-between">
                      <span
                        className="inline-flex h-10 w-10 items-center justify-center rounded-xl text-white shadow-sm"
                        style={{ backgroundColor: lab.accent }}
                      >
                        <Icon className="h-5 w-5" />
                      </span>
                      <span className="rounded-full bg-neuro-subtle px-2.5 py-0.5 text-[11px] font-semibold text-neuro-muted">
                        {lab.category}
                      </span>
                    </div>
                    <h3 className="mt-4 text-lg font-bold text-neuro-navy">
                      {lab.title}
                    </h3>
                    <p className="mt-2 text-sm leading-relaxed text-neuro-muted">
                      {lab.description}
                    </p>
                  </div>
                  <Link
                    href={lab.route}
                    className="mt-5 inline-flex items-center gap-1.5 text-sm font-semibold text-neuro-blue hover:gap-2.5"
                    style={{ transition: "all 150ms ease" }}
                  >
                    Open module
                    <ArrowRight className="h-4 w-4" />
                  </Link>
                </motion.div>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
}
