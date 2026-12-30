"use client";

import { useCallback, useEffect, useState } from "react";
import { Play } from "lucide-react";
import { api } from "@/lib/api";
import {
  OverlayComparisonChart,
  VoltageTraceChart,
} from "@/components/charts/SimulationCharts";
import {
  ErrorBanner,
  LoadingState,
  MetricCard,
  PageHeader,
  SliderField,
} from "@/components/ui/Primitives";
import type { RefractoryPeriodResponse } from "@/types/neurobridge";

export default function RefractoryPeriodPage() {
  const [mode, setMode] = useState<"comparison" | "relative">("comparison");
  const [sharedI, setSharedI] = useState(3.5);
  const [tRefA, setTRefA] = useState(1.5);
  const [tRefB, setTRefB] = useState(8.0);
  const [duration, setDuration] = useState(150);

  const [relI, setRelI] = useState(3.2);
  const [relTau, setRelTau] = useState(6.0);
  const [relElev, setRelElev] = useState(15.0);

  const [res, setRes] = useState<RefractoryPeriodResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const run = useCallback(
    async (activeMode: "comparison" | "relative") => {
      setLoading(true);
      setError(null);
      try {
        const payload =
          activeMode === "comparison"
            ? {
                mode: "comparison" as const,
                I_inj: sharedI,
                t_ref_a: tRefA,
                t_ref_b: tRefB,
                duration,
              }
            : {
                mode: "relative" as const,
                I_inj: relI,
                t_ref_relative: 2.5,
                rel_ref_decay: relTau,
                rel_ref_elevation: relElev,
                duration: 120,
              };
        const out = await api.runRefractoryPeriod(payload);
        setRes(out);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Refractory simulation failed.");
      } finally {
        setLoading(false);
      }
    },
    [duration, relElev, relI, relTau, sharedI, tRefA, tRefB]
  );

  useEffect(() => {
    run(mode);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mode]);

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 3 · Biophysical Dynamics"
        title="Refractory Period Laboratory"
        subtitle="Isolate absolute refractory period (Nav inactivation ceiling) in controlled Scenario A vs. Scenario B runs, or inspect dynamic exponential threshold recovery."
      />

      <div className="flex flex-wrap gap-2">
        <button
          type="button"
          onClick={() => setMode("comparison")}
          className={`rounded-xl px-4 py-2 text-sm font-semibold transition ${
            mode === "comparison"
              ? "bg-neuro-violet text-white shadow-sm"
              : "border border-neuro-border bg-white text-neuro-muted hover:text-neuro-ink"
          }`}
        >
          Scenario A vs Scenario B
        </button>
        <button
          type="button"
          onClick={() => setMode("relative")}
          className={`rounded-xl px-4 py-2 text-sm font-semibold transition ${
            mode === "relative"
              ? "bg-neuro-violet text-white shadow-sm"
              : "border border-neuro-border bg-white text-neuro-muted hover:text-neuro-ink"
          }`}
        >
          Relative Refractory Recovery
        </button>
      </div>

      {/* Controls */}
      <div className="neuro-card p-6">
        {mode === "comparison" ? (
          <div className="grid gap-5 md:grid-cols-4 md:items-end">
            <SliderField
              label="Shared Current (I_inj)"
              value={sharedI}
              min={2}
              max={8}
              step={0.2}
              unit="nA"
              onChange={setSharedI}
            />
            <SliderField
              label="Scenario A t_ref"
              value={tRefA}
              min={0.5}
              max={5}
              step={0.5}
              unit="ms"
              onChange={setTRefA}
            />
            <SliderField
              label="Scenario B t_ref"
              value={tRefB}
              min={4}
              max={15}
              step={0.5}
              unit="ms"
              onChange={setTRefB}
            />
            <SliderField
              label="Epoch Duration"
              value={duration}
              min={80}
              max={300}
              step={10}
              unit="ms"
              onChange={setDuration}
            />
          </div>
        ) : (
          <div className="grid gap-5 md:grid-cols-3">
            <SliderField
              label="Input Current"
              value={relI}
              min={1}
              max={7}
              step={0.2}
              unit="nA"
              onChange={setRelI}
            />
            <SliderField
              label="Recovery Constant (τ_rel)"
              value={relTau}
              min={2}
              max={15}
              step={0.5}
              unit="ms"
              onChange={setRelTau}
            />
            <SliderField
              label="Threshold Elevation (ΔV)"
              value={relElev}
              min={5}
              max={30}
              step={1}
              unit="mV"
              onChange={setRelElev}
            />
          </div>
        )}
        <div className="mt-5">
          <button
            type="button"
            disabled={loading}
            onClick={() => run(mode)}
            className="neuro-btn-primary"
          >
            <Play className="h-4 w-4" /> Run Refractory Simulation
          </button>
        </div>
      </div>

      {error && <ErrorBanner message={error} onRetry={() => run(mode)} />}
      {loading && !res ? (
        <LoadingState label="Computing refractory scenarios…" />
      ) : res?.mode === "comparison" && res.scenario_a && res.scenario_b && res.comparison ? (
        <div className="space-y-5">
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <MetricCard
              label={`Scenario A (${tRefA.toFixed(1)} ms)`}
              value={`${res.scenario_a.metrics.spike_count} spikes`}
              subtext={`${res.scenario_a.metrics.firing_rate_hz.toFixed(1)} Hz · max ${res.comparison.ceiling_a_hz.toFixed(0)} Hz`}
              accent="text-neuro-sky"
            />
            <MetricCard
              label={`Scenario B (${tRefB.toFixed(1)} ms)`}
              value={`${res.scenario_b.metrics.spike_count} spikes`}
              subtext={`${res.scenario_b.metrics.firing_rate_hz.toFixed(1)} Hz · max ${res.comparison.ceiling_b_hz.toFixed(0)} Hz`}
              accent="text-neuro-violet"
            />
            <MetricCard
              label="Spike Reduction"
              value={`${res.comparison.spike_difference}`}
              subtext="Fewer spikes in Scenario B"
              accent="text-neuro-amber"
            />
            <MetricCard
              label="Frequency Suppression"
              value={`${res.comparison.percent_reduction.toFixed(1)}%`}
              subtext={`Δ = ${res.comparison.frequency_difference_hz.toFixed(1)} Hz`}
              accent="text-neuro-emerald"
            />
          </div>

          <div className="neuro-card p-5">
            <OverlayComparisonChart
              traceA={res.scenario_a}
              traceB={res.scenario_b}
              labelA={`Scenario A (t_ref = ${tRefA.toFixed(1)} ms)`}
              labelB={`Scenario B (t_ref = ${tRefB.toFixed(1)} ms)`}
              height={400}
            />
          </div>
        </div>
      ) : res?.mode === "relative" && res.relative_trace ? (
        <div className="space-y-5">
          <div className="grid gap-4 sm:grid-cols-3">
            <MetricCard
              label="Spike Count"
              value={res.relative_trace.metrics.spike_count}
              subtext={`${res.relative_trace.metrics.firing_rate_hz.toFixed(1)} Hz`}
              accent="text-neuro-blue"
            />
            <MetricCard
              label="Peak Effective Threshold"
              value={`${res.peak_threshold_mv?.toFixed(1) ?? "-40.0"} mV`}
              subtext="Baseline: -55.0 mV"
              accent="text-neuro-amber"
            />
            <MetricCard
              label="Mean ISI"
              value={
                res.relative_trace.metrics.mean_isi_ms > 0
                  ? `${res.relative_trace.metrics.mean_isi_ms.toFixed(2)} ms`
                  : "N/A"
              }
              subtext={`τ_rel = ${relTau.toFixed(1)} ms`}
              accent="text-neuro-violet"
            />
          </div>
          <div className="neuro-card p-5">
            <VoltageTraceChart
              trace={res.relative_trace}
              title={`Dynamic Relative Refractory Threshold — ${res.relative_trace.metrics.spike_count} Spikes`}
              showPhases={false}
            />
          </div>
        </div>
      ) : null}

      <div className="grid gap-4 md:grid-cols-2">
        <div className="neuro-card border-l-4 border-l-neuro-rose p-5 text-sm leading-relaxed text-neuro-muted">
          <h3 className="mb-1.5 font-bold text-neuro-navy">
            1. Voltage-Gated Na⁺ Inactivation (Absolute)
          </h3>
          During the action potential peak, the inactivation h-gate physically blocks open Na⁺ channels. No stimulus can evoke another spike until repolarization resets the gate, enforcing f_max = 1000 / t_ref.
        </div>
        <div className="neuro-card border-l-4 border-l-neuro-violet p-5 text-sm leading-relaxed text-neuro-muted">
          <h3 className="mb-1.5 font-bold text-neuro-navy">
            2. Delayed-Rectifier K⁺ Conductance (Relative)
          </h3>
          Lingering outward K⁺ current hyperpolarizes the membrane after the absolute refractory window, modeled here via exponential threshold decay V_thresh_eff(t) = V_thresh + ΔV_rel · exp(-(t - t_spike - t_ref) / τ_rel).
        </div>
      </div>
    </div>
  );
}
