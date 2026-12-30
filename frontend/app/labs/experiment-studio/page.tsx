"use client";

import { useCallback, useEffect, useState } from "react";
import { CheckCircle2, Download, Play } from "lucide-react";
import { api } from "@/lib/api";
import { downloadFiCurveCsv, downloadSimulationCsv } from "@/lib/csv";
import { useMissionProgress } from "@/hooks/useSessionStore";
import {
  ActivationCurveChart,
  FiCurveChart,
  OverlayComparisonChart,
  VoltageTraceChart,
} from "@/components/charts/SimulationCharts";
import {
  ErrorBanner,
  LoadingState,
  PageHeader,
  SliderField,
} from "@/components/ui/Primitives";
import type {
  ExperimentMission,
  NeuronExperimentResponse,
} from "@/types/neurobridge";

const MISSIONS: { key: ExperimentMission; label: string }[] = [
  { key: "rheobase", label: "01 · Threshold Discovery" },
  { key: "recovery", label: "02 · Recovery Challenge" },
  { key: "fi_curve", label: "03 · Signal Strength (f–I)" },
  { key: "bio_ai", label: "04 · Bio-AI Comparison" },
];

export default function ExperimentStudioPage() {
  const [mission, setMission] = useState<ExperimentMission>("rheobase");
  const [res, setRes] = useState<NeuronExperimentResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [m1I, setM1I] = useState(1.2);
  const [m2I, setM2I] = useState(4.0);
  const [m3Max, setM3Max] = useState(5.0);
  const [m4I, setM4I] = useState(2.5);
  const [m4W, setM4W] = useState(1.2);
  const [m4B, setM4B] = useState(0.2);

  const { progress, completedCount, markComplete } = useMissionProgress();

  const runMission = useCallback(
    async (target: ExperimentMission) => {
      setLoading(true);
      setError(null);
      try {
        const out = await api.runNeuronExperiment({
          mission: target,
          I_inj: m1I,
          shared_current: m2I,
          fi_max_current: m3Max,
          fi_points: 15,
          bio_current: m4I,
          weight: m4W,
          bias: m4B,
        });
        setRes(out);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Mission execution failed.");
      } finally {
        setLoading(false);
      }
    },
    [m1I, m2I, m3Max, m4B, m4I, m4W]
  );

  useEffect(() => {
    runMission(mission);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mission]);

  const pct = Math.round((completedCount / 4) * 100);

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 5 · Mission-Based Inquiry"
        title="Neuro Experiment Studio"
        subtitle="Execute four hypothesis-driven virtual electrophysiology missions verified directly against the FastAPI LIF and Perceptron engine."
      />

      {/* Mission Progress HUD */}
      <div className="neuro-card p-5">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2 text-xs font-bold uppercase tracking-wider">
          <span className="text-neuro-muted">Mission Completion Tracker</span>
          <span className="text-neuro-blue">
            {completedCount} / 4 Missions Verified ({pct}%)
          </span>
        </div>
        <div className="h-2.5 overflow-hidden rounded-full bg-neuro-subtle">
          <div
            className="h-full rounded-full bg-gradient-to-r from-neuro-blue to-neuro-cyan transition-all duration-500"
            style={{ width: `${pct}%` }}
          />
        </div>
      </div>

      {/* Mission Selector Tabs */}
      <div className="flex flex-wrap gap-2">
        {MISSIONS.map((m) => (
          <button
            key={m.key}
            type="button"
            onClick={() => setMission(m.key)}
            className={`inline-flex items-center gap-1.5 rounded-xl px-4 py-2 text-sm font-semibold transition ${
              mission === m.key
                ? "bg-neuro-blue text-white shadow-sm"
                : "border border-neuro-border bg-white text-neuro-muted hover:text-neuro-ink"
            }`}
          >
            {progress[m.key] && <CheckCircle2 className="h-4 w-4 text-emerald-400" />}
            {m.label}
          </button>
        ))}
      </div>

      {/* Controls */}
      <div className="neuro-card space-y-4 p-6">
        {mission === "rheobase" && (
          <SliderField
            label="Injected Current (I_inj)"
            value={m1I}
            min={0.5}
            max={3.5}
            step={0.1}
            unit="nA"
            hint="Try values below and above the 1.50 nA rheobase threshold."
            onChange={setM1I}
          />
        )}
        {mission === "recovery" && (
          <SliderField
            label="Shared Suprathreshold Current"
            value={m2I}
            min={2}
            max={6}
            step={0.2}
            unit="nA"
            hint="Compares Condition A (1.5 ms) vs Condition B (7.0 ms)."
            onChange={setM2I}
          />
        )}
        {mission === "fi_curve" && (
          <SliderField
            label="Max Current for 15-Point Sweep"
            value={m3Max}
            min={3}
            max={8}
            step={0.5}
            unit="nA"
            onChange={setM3Max}
          />
        )}
        {mission === "bio_ai" && (
          <div className="grid gap-5 md:grid-cols-3">
            <SliderField
              label="Input Current (I_inj)"
              value={m4I}
              min={0.5}
              max={5}
              step={0.5}
              unit="nA"
              onChange={setM4I}
            />
            <SliderField
              label="Perceptron Weight (w₁)"
              value={m4W}
              min={-2}
              max={2}
              step={0.2}
              unit=""
              onChange={setM4W}
            />
            <SliderField
              label="Perceptron Bias (b)"
              value={m4B}
              min={-2}
              max={2}
              step={0.2}
              unit=""
              onChange={setM4B}
            />
          </div>
        )}
        <div className="flex flex-wrap gap-3">
          <button
            type="button"
            disabled={loading}
            onClick={() => runMission(mission)}
            className="neuro-btn-primary"
          >
            <Play className="h-4 w-4" /> Run Mission
          </button>
          <button
            type="button"
            onClick={() => markComplete(mission, !progress[mission])}
            className="neuro-btn-secondary"
          >
            <CheckCircle2 className="h-4 w-4 text-neuro-emerald" />
            {progress[mission] ? "Verified (Click to Unmark)" : "Mark Mission Completed"}
          </button>
        </div>
      </div>

      {error && <ErrorBanner message={error} onRetry={() => runMission(mission)} />}
      {loading && !res ? (
        <LoadingState label="Executing experiment mission…" />
      ) : res && res.mission === mission ? (
        <div className="neuro-card space-y-5 p-6">
          <div>
            <h2 className="text-xl font-extrabold text-neuro-navy">{res.title}</h2>
            <p className="mt-1 text-sm text-neuro-muted">{res.objective}</p>
            <p className="mt-3 rounded-xl bg-blue-50 px-4 py-3 text-sm font-medium text-blue-950">
              {res.summary}
            </p>
          </div>

          {res.rheobase_trace && (
            <>
              <VoltageTraceChart trace={res.rheobase_trace} showPhases={false} />
              <button
                type="button"
                onClick={() =>
                  downloadSimulationCsv(
                    res.rheobase_trace!,
                    `mission01_rheobase_${m1I.toFixed(1)}nA.csv`
                  )
                }
                className="neuro-btn-secondary text-xs"
              >
                <Download className="h-4 w-4" /> Export Mission 01 CSV
              </button>
            </>
          )}

          {res.recovery_a && res.recovery_b && (
            <OverlayComparisonChart
              traceA={res.recovery_a}
              traceB={res.recovery_b}
              labelA="Condition A (1.5 ms)"
              labelB="Condition B (7.0 ms)"
              height={390}
            />
          )}

          {res.fi_curve && (
            <>
              <FiCurveChart fi={res.fi_curve} />
              <button
                type="button"
                onClick={() =>
                  downloadFiCurveCsv(
                    res.fi_curve!,
                    `mission03_fi_curve_max${m3Max.toFixed(1)}nA.csv`
                  )
                }
                className="neuro-btn-secondary text-xs"
              >
                <Download className="h-4 w-4" /> Export f–I Curve CSV
              </button>
            </>
          )}

          {res.bio_ai_biological && res.bio_ai_artificial && (
            <div className="grid gap-5 lg:grid-cols-2">
              <VoltageTraceChart
                trace={res.bio_ai_biological}
                title={`Biological LIF — ${res.bio_ai_biological.metrics.spike_count} Spikes`}
                height={310}
                showPhases={false}
              />
              <ActivationCurveChart result={res.bio_ai_artificial} height={310} />
            </div>
          )}
        </div>
      ) : null}
    </div>
  );
}
