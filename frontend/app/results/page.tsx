"use client";

import { useCallback, useEffect, useState } from "react";
import { Download, Trash2 } from "lucide-react";
import { api } from "@/lib/api";
import { downloadSimulationCsv } from "@/lib/csv";
import { useSessionRuns } from "@/hooks/useSessionStore";
import {
  BarMetricChart,
  OverlayComparisonChart,
} from "@/components/charts/SimulationCharts";
import {
  ErrorBanner,
  LoadingState,
  MetricCard,
  PageHeader,
} from "@/components/ui/Primitives";
import type { ResultsResponse } from "@/types/neurobridge";

export default function ResultsPage() {
  const [benchmarks, setBenchmarks] = useState<ResultsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [confirmClear, setConfirmClear] = useState(false);
  const [compareA, setCompareA] = useState(0);
  const [compareB, setCompareB] = useState(1);

  const { runs: sessionRuns, clearRuns } = useSessionRuns();

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await api.results();
      setBenchmarks(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load benchmark results.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  const combinedItems = benchmarks
    ? benchmarks.runs.map((r) => ({
        label: r.name,
        spikes: r.metrics.spike_count,
        freq: r.metrics.firing_rate_hz,
        time: r.time,
        voltage: r.voltage,
      }))
    : [];

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 6 · Analytics & Export"
        title="Results Dashboard"
        subtitle="Inspect stateless server-computed reference benchmarks alongside custom simulations saved from your interactive browser session."
      />

      {error && <ErrorBanner message={error} onRetry={load} />}
      {loading ? (
        <LoadingState label="Computing benchmark results on backend…" />
      ) : benchmarks ? (
        <>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <MetricCard
              label="Server Benchmarks"
              value={benchmarks.total_runs}
              subtext="Preset regimes computed live"
              accent="text-neuro-blue"
            />
            <MetricCard
              label="Benchmark Spikes"
              value={benchmarks.total_spikes}
              subtext="Total across presets"
              accent="text-neuro-amber"
            />
            <MetricCard
              label="Avg Benchmark Rate"
              value={`${benchmarks.average_firing_rate_hz.toFixed(1)} Hz`}
              accent="text-neuro-violet"
            />
            <MetricCard
              label="Saved Session Runs"
              value={sessionRuns.length}
              subtext="Stored locally in browser"
              accent="text-neuro-emerald"
            />
          </div>

          {/* Bar charts */}
          <div className="grid gap-5 lg:grid-cols-2">
            <div className="neuro-card p-5">
              <BarMetricChart
                labels={benchmarks.runs.map((_, i) => `P${i + 1}`)}
                values={benchmarks.runs.map((r) =>
                  Number(r.metrics.firing_rate_hz.toFixed(1))
                )}
                title="Firing Frequency Across Reference Presets (Hz)"
                yLabel="Frequency (Hz)"
                color="#2563EB"
              />
            </div>
            <div className="neuro-card p-5">
              <BarMetricChart
                labels={benchmarks.runs.map((_, i) => `P${i + 1}`)}
                values={benchmarks.runs.map((r) => r.metrics.spike_count)}
                title="Action Potential Count per Preset"
                yLabel="Spikes"
                color="#7C3AED"
              />
            </div>
          </div>

          {/* Benchmark overlay comparison */}
          {combinedItems.length >= 2 && (
            <div className="neuro-card space-y-4 p-6">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <h2 className="text-lg font-extrabold text-neuro-navy">
                  Benchmark Scenario Comparison
                </h2>
                <div className="flex flex-wrap gap-3 text-xs">
                  <select
                    value={compareA}
                    onChange={(e) => setCompareA(Number(e.target.value))}
                    className="neuro-input w-auto"
                  >
                    {combinedItems.map((item, i) => (
                      <option key={`a-${item.label}`} value={i}>
                        A: {item.label}
                      </option>
                    ))}
                  </select>
                  <select
                    value={compareB}
                    onChange={(e) => setCompareB(Number(e.target.value))}
                    className="neuro-input w-auto"
                  >
                    {combinedItems.map((item, i) => (
                      <option key={`b-${item.label}`} value={i}>
                        B: {item.label}
                      </option>
                    ))}
                  </select>
                </div>
              </div>
              <OverlayComparisonChart
                traceA={combinedItems[compareA]}
                traceB={combinedItems[compareB]}
                labelA={combinedItems[compareA].label}
                labelB={combinedItems[compareB].label}
                height={360}
              />
            </div>
          )}

          {/* Server Benchmarks Table */}
          <div className="neuro-card overflow-hidden p-6">
            <h2 className="mb-1 text-lg font-extrabold text-neuro-navy">
              Reference Benchmark Ledger
            </h2>
            <p className="mb-4 text-xs text-neuro-muted">{benchmarks.note}</p>
            <div className="overflow-x-auto">
              <table className="w-full min-w-[660px] text-left text-xs">
                <thead className="border-b border-neuro-border bg-neuro-subtle text-neuro-navy">
                  <tr>
                    <th className="p-3 font-bold">Preset</th>
                    <th className="p-3 font-bold">I_inj (nA)</th>
                    <th className="p-3 font-bold">t_ref (ms)</th>
                    <th className="p-3 font-bold">Spikes</th>
                    <th className="p-3 font-bold">Rate (Hz)</th>
                    <th className="p-3 font-bold">Regime</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-neuro-border">
                  {benchmarks.runs.map((r) => (
                    <tr key={r.id}>
                      <td className="p-3 font-semibold text-neuro-ink">{r.name}</td>
                      <td className="p-3 font-mono">
                        {Number(r.parameters.I_inj).toFixed(2)}
                      </td>
                      <td className="p-3 font-mono">
                        {Number(r.parameters.t_ref).toFixed(1)}
                      </td>
                      <td className="p-3 font-mono font-bold text-neuro-blue">
                        {r.metrics.spike_count}
                      </td>
                      <td className="p-3 font-mono">
                        {r.metrics.firing_rate_hz.toFixed(1)}
                      </td>
                      <td className="p-3 text-neuro-muted">
                        {r.metrics.spike_detected ? "Spiking" : "Subthreshold"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Custom Session History */}
          <div className="neuro-card p-6">
            <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="text-lg font-extrabold text-neuro-navy">
                  Your Saved Session Runs
                </h2>
                <p className="text-xs text-neuro-muted">
                  Use &ldquo;Run &amp; Save to Results History&rdquo; in Action Potential Lab to store custom runs locally.
                </p>
              </div>
              {sessionRuns.length > 0 &&
                (!confirmClear ? (
                  <button
                    type="button"
                    onClick={() => setConfirmClear(true)}
                    className="neuro-btn-secondary px-3 py-1.5 text-xs text-neuro-rose"
                  >
                    <Trash2 className="h-3.5 w-3.5" /> Clear History
                  </button>
                ) : (
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        clearRuns();
                        setConfirmClear(false);
                      }}
                      className="rounded-lg bg-neuro-rose px-3 py-1.5 text-xs font-semibold text-white"
                    >
                      Confirm Clear
                    </button>
                    <button
                      type="button"
                      onClick={() => setConfirmClear(false)}
                      className="neuro-btn-secondary px-3 py-1.5 text-xs"
                    >
                      Cancel
                    </button>
                  </div>
                ))}
            </div>
            {sessionRuns.length === 0 ? (
              <p className="rounded-xl bg-neuro-canvas p-6 text-center text-sm text-neuro-muted">
                No custom runs saved yet in this browser.
              </p>
            ) : (
              <div className="space-y-2">
                {sessionRuns.map((run) => (
                  <div
                    key={run.id}
                    className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-neuro-border bg-neuro-canvas px-4 py-3 text-xs"
                  >
                    <div>
                      <div className="font-bold text-neuro-ink">{run.name}</div>
                      <div className="text-neuro-muted">
                        {run.lab} · {new Date(run.timestamp).toLocaleString()} ·{" "}
                        <strong>{run.trace.metrics.spike_count} spikes</strong> (
                        {run.trace.metrics.firing_rate_hz.toFixed(1)} Hz)
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() =>
                        downloadSimulationCsv(
                          run.trace,
                          `neurobridge_run_${run.id}.csv`
                        )
                      }
                      className="inline-flex items-center gap-1.5 rounded-lg border border-neuro-border bg-white px-3 py-1.5 font-semibold text-neuro-blue hover:bg-blue-50"
                    >
                      <Download className="h-3.5 w-3.5" /> CSV
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </>
      ) : null}
    </div>
  );
}
