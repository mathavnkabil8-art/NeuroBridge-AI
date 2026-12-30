"use client";

import { useCallback, useEffect, useState } from "react";
import { Download, Play, RotateCcw, Save } from "lucide-react";
import { api } from "@/lib/api";
import { downloadSimulationCsv } from "@/lib/csv";
import { useSessionRuns } from "@/hooks/useSessionStore";
import {
  SpikeRasterChart,
  VoltageTraceChart,
} from "@/components/charts/SimulationCharts";
import {
  ErrorBanner,
  LoadingState,
  MetricCard,
  PageHeader,
  SliderField,
} from "@/components/ui/Primitives";
import type {
  ActionPotentialRequest,
  PresetConfig,
  SimulationTraceResponse,
} from "@/types/neurobridge";

const DEFAULT_PARAMS: ActionPotentialRequest = {
  V_rest: -70,
  V_thresh: -55,
  V_reset: -70,
  tau_m: 20,
  R_m: 10,
  I_inj: 2.2,
  t_ref: 3.0,
  duration: 150,
  dt: 0.1,
};

export default function ActionPotentialPage() {
  const [params, setParams] = useState<ActionPotentialRequest>(DEFAULT_PARAMS);
  const [presets, setPresets] = useState<Record<string, PresetConfig>>({});
  const [selectedPreset, setSelectedPreset] = useState("Custom Configuration");
  const [result, setResult] = useState<SimulationTraceResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [showPhases, setShowPhases] = useState(true);
  const [showRefractory, setShowRefractory] = useState(true);
  const [cursorTime, setCursorTime] = useState<number>(75);
  const [savedMsg, setSavedMsg] = useState<string | null>(null);

  const { saveRun } = useSessionRuns();

  const runSimulation = useCallback(
    async (req: ActionPotentialRequest, recordHistory = false) => {
      setLoading(true);
      setError(null);
      setSavedMsg(null);
      try {
        const res = await api.runActionPotential(req);
        setResult(res);
        setCursorTime((prev) => Math.min(prev, req.duration));
        if (recordHistory) {
          saveRun(
            `LIF (I=${req.I_inj.toFixed(1)} nA, t_ref=${req.t_ref.toFixed(1)} ms)`,
            "Action Potential Lab",
            res
          );
          setSavedMsg("Saved to session history.");
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : "Simulation failed.");
      } finally {
        setLoading(false);
      }
    },
    [saveRun]
  );

  useEffect(() => {
    api
      .labDetail("action-potential")
      .then((d) => setPresets(d.presets || {}))
      .catch(() => undefined);
    runSimulation(DEFAULT_PARAMS, false);
  }, [runSimulation]);

  const handlePresetChange = (name: string) => {
    setSelectedPreset(name);
    if (name !== "Custom Configuration" && presets[name]) {
      const p = presets[name];
      const next: ActionPotentialRequest = {
        V_rest: p.V_rest,
        V_thresh: p.V_thresh,
        V_reset: p.V_reset,
        tau_m: p.tau_m,
        R_m: p.R_m,
        I_inj: p.I_inj,
        t_ref: p.t_ref,
        duration: p.duration,
        dt: p.dt,
      };
      setParams(next);
      runSimulation(next, false);
    }
  };

  const updateParam = <K extends keyof ActionPotentialRequest>(
    key: K,
    value: ActionPotentialRequest[K]
  ) => {
    setSelectedPreset("Custom Configuration");
    setParams((prev) => ({ ...prev, [key]: value }));
  };

  // Cursor phase readout derived directly from real backend arrays
  let instV = params.V_rest;
  let instPhase = "RESTING EQUILIBRIUM";
  let instColor = "text-neuro-blue";
  if (result && result.time.length > 0) {
    const idx = Math.max(
      0,
      Math.min(result.time.length - 1, Math.round(cursorTime / params.dt))
    );
    instV = result.voltage[idx];
    if (result.is_spike[idx]) {
      instPhase = "ACTION POTENTIAL PEAK";
      instColor = "text-neuro-amber";
    } else if (result.is_refractory[idx]) {
      instPhase = "ABSOLUTE REFRACTORY RECOVERY";
      instColor = "text-neuro-violet";
    } else if (instV >= params.V_thresh - 2.5) {
      instPhase = "CRITICAL DEPOLARIZATION";
      instColor = "text-neuro-amber";
    } else if (instV > params.V_rest + 1.0) {
      instPhase = "PASSIVE RC CHARGING";
      instColor = "text-neuro-sky";
    }
  }

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 2 · LIF Electrophysiology"
        title="Action Potential Laboratory"
        subtitle="Adjust membrane biophysics and run the Forward Euler Leaky Integrate-and-Fire solver: τₘ · (dV/dt) = -(V - V_rest) + Rₘ · I_inj."
      />

      <div className="grid gap-6 lg:grid-cols-12">
        {/* Controls Column */}
        <div className="neuro-card space-y-5 p-6 lg:col-span-4">
          <h2 className="text-base font-extrabold text-neuro-navy">
            Electrophysiology Controls
          </h2>

          <div>
            <label className="mb-1.5 block text-xs font-bold uppercase tracking-wider text-neuro-muted">
              Guided Preset
            </label>
            <select
              value={selectedPreset}
              onChange={(e) => handlePresetChange(e.target.value)}
              className="neuro-input"
            >
              <option value="Custom Configuration">Custom Configuration</option>
              {Object.keys(presets).map((name) => (
                <option key={name} value={name}>
                  {name}
                </option>
              ))}
            </select>
            {selectedPreset !== "Custom Configuration" && presets[selectedPreset] && (
              <p className="mt-2 rounded-lg bg-blue-50 p-2.5 text-xs text-blue-900">
                {presets[selectedPreset].description}
              </p>
            )}
          </div>

          <div className="space-y-4 border-t border-neuro-border pt-4">
            <SliderField
              label="Injected Current (I_inj)"
              value={params.I_inj}
              min={0}
              max={10}
              step={0.1}
              unit="nA"
              hint="Typical rheobase is ~1.50 nA."
              onChange={(v) => updateParam("I_inj", v)}
            />
            <SliderField
              label="Membrane Resistance (Rₘ)"
              value={params.R_m}
              min={1}
              max={50}
              step={0.5}
              unit="MΩ"
              onChange={(v) => updateParam("R_m", v)}
            />
            <SliderField
              label="Time Constant (τₘ)"
              value={params.tau_m}
              min={2}
              max={50}
              step={1}
              unit="ms"
              onChange={(v) => updateParam("tau_m", v)}
            />
            <SliderField
              label="Resting Potential (V_rest)"
              value={params.V_rest}
              min={-90}
              max={-50}
              step={1}
              unit="mV"
              onChange={(v) => updateParam("V_rest", v)}
            />
            <SliderField
              label="Firing Threshold (V_thresh)"
              value={params.V_thresh}
              min={-65}
              max={-35}
              step={1}
              unit="mV"
              onChange={(v) => updateParam("V_thresh", v)}
            />
            <SliderField
              label="Reset Potential (V_reset)"
              value={params.V_reset}
              min={-90}
              max={-55}
              step={1}
              unit="mV"
              onChange={(v) => updateParam("V_reset", v)}
            />
            <SliderField
              label="Refractory Period (t_ref)"
              value={params.t_ref}
              min={0.5}
              max={15}
              step={0.5}
              unit="ms"
              onChange={(v) => updateParam("t_ref", v)}
            />
            <SliderField
              label="Duration"
              value={params.duration}
              min={20}
              max={500}
              step={10}
              unit="ms"
              onChange={(v) => updateParam("duration", v)}
            />
            <div>
              <label className="mb-1 block text-xs font-semibold text-neuro-ink">
                Integration Step (dt)
              </label>
              <select
                value={params.dt}
                onChange={(e) => updateParam("dt", parseFloat(e.target.value))}
                className="neuro-input"
              >
                <option value={0.05}>0.05 ms</option>
                <option value={0.1}>0.10 ms</option>
                <option value={0.2}>0.20 ms</option>
                <option value={0.5}>0.50 ms</option>
              </select>
            </div>
          </div>

          <div className="flex flex-wrap gap-2 pt-2">
            <button
              type="button"
              disabled={loading}
              onClick={() => runSimulation(params, false)}
              className="neuro-btn-primary flex-1"
            >
              <Play className="h-4 w-4" /> Run Simulation
            </button>
            <button
              type="button"
              onClick={() => {
                setSelectedPreset("Custom Configuration");
                setParams(DEFAULT_PARAMS);
                runSimulation(DEFAULT_PARAMS, false);
              }}
              className="neuro-btn-secondary px-3"
              title="Reset Defaults"
            >
              <RotateCcw className="h-4 w-4" />
            </button>
          </div>
          <button
            type="button"
            disabled={!result || loading}
            onClick={() => runSimulation(params, true)}
            className="neuro-btn-secondary w-full"
          >
            <Save className="h-4 w-4" /> Run &amp; Save to Results History
          </button>
          {savedMsg && (
            <p className="text-center text-xs font-semibold text-neuro-emerald">
              {savedMsg}
            </p>
          )}
        </div>

        {/* Results Column */}
        <div className="space-y-5 lg:col-span-8">
          {error && (
            <ErrorBanner message={error} onRetry={() => runSimulation(params, false)} />
          )}

          {loading && !result ? (
            <LoadingState label="Integrating LIF differential equation…" />
          ) : (
            result && (
              <>
                {/* Regime banner */}
                <div className="neuro-card flex flex-wrap items-center justify-between gap-2 px-5 py-3">
                  <span className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                    Simulation Regime
                  </span>
                  <span
                    className={`neuro-pill ${
                      result.metrics.spike_detected
                        ? "border-emerald-200 bg-emerald-50 text-neuro-emerald"
                        : "border-amber-200 bg-amber-50 text-neuro-amber"
                    }`}
                  >
                    {result.metrics.spike_detected
                      ? "SPIKE DETECTED (SUPRATHRESHOLD)"
                      : "SUBTHRESHOLD (PASSIVE CHARGING)"}
                  </span>
                </div>

                {/* 8 KPI cards */}
                <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
                  <MetricCard
                    label="Spike Count"
                    value={result.metrics.spike_count}
                    subtext={`Rheobase: ${result.metrics.rheobase_current_na.toFixed(2)} nA`}
                    accent="text-neuro-blue"
                  />
                  <MetricCard
                    label="Firing Rate"
                    value={`${result.metrics.firing_rate_hz.toFixed(1)} Hz`}
                    subtext={`Max: ${result.metrics.max_theoretical_frequency_hz?.toFixed(0) ?? "∞"} Hz`}
                    accent="text-neuro-amber"
                  />
                  <MetricCard
                    label="Peak Potential"
                    value={`${result.metrics.peak_voltage_mv.toFixed(1)} mV`}
                    subtext={`V_rest: ${params.V_rest.toFixed(0)} mV`}
                    accent="text-neuro-violet"
                  />
                  <MetricCard
                    label="Time to Peak"
                    value={
                      result.metrics.time_to_peak_ms !== null
                        ? `${result.metrics.time_to_peak_ms.toFixed(1)} ms`
                        : "N/A"
                    }
                    subtext={`dt: ${params.dt} ms`}
                    accent="text-neuro-sky"
                  />
                  <MetricCard
                    label="Mean Vₘ"
                    value={`${result.metrics.mean_voltage_mv.toFixed(1)} mV`}
                    accent="text-neuro-ink"
                  />
                  <MetricCard
                    label="Mean ISI"
                    value={
                      result.metrics.mean_isi_ms > 0
                        ? `${result.metrics.mean_isi_ms.toFixed(2)} ms`
                        : "N/A"
                    }
                    subtext={`t_ref: ${params.t_ref.toFixed(1)} ms`}
                    accent="text-neuro-indigo"
                  />
                  <MetricCard
                    label="Asymptote V∞"
                    value={`${result.metrics.asymptotic_potential_mv.toFixed(1)} mV`}
                    accent="text-neuro-emerald"
                  />
                  <MetricCard
                    label="Steps"
                    value={result.metrics.step_count}
                    subtext={`${params.duration} ms epoch`}
                    accent="text-neuro-muted"
                  />
                </div>

                {/* Scrubber */}
                <div className="neuro-card space-y-3 p-5">
                  <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                    <span className="font-bold uppercase tracking-wider text-neuro-muted">
                      Trajectory Time Cursor
                    </span>
                    <div className="flex flex-wrap items-center gap-4">
                      <span className="font-mono font-bold text-neuro-ink">
                        t = {cursorTime.toFixed(2)} ms
                      </span>
                      <span className={`font-mono font-bold ${instColor}`}>
                        Vₘ = {instV.toFixed(2)} mV
                      </span>
                      <span className={`font-bold ${instColor}`}>{instPhase}</span>
                    </div>
                  </div>
                  <input
                    type="range"
                    min={0}
                    max={params.duration}
                    step={params.dt}
                    value={Math.min(cursorTime, params.duration)}
                    onChange={(e) => setCursorTime(parseFloat(e.target.value))}
                    className="neuro-slider"
                  />
                </div>

                {/* Charts */}
                <div className="neuro-card space-y-3 p-5">
                  <div className="flex flex-wrap items-center justify-between gap-3 text-xs">
                    <div className="flex flex-wrap items-center gap-4">
                      <label className="flex items-center gap-1.5 font-medium text-neuro-ink">
                        <input
                          type="checkbox"
                          checked={showPhases}
                          onChange={(e) => setShowPhases(e.target.checked)}
                        />
                        Biological phase annotations
                      </label>
                      <label className="flex items-center gap-1.5 font-medium text-neuro-ink">
                        <input
                          type="checkbox"
                          checked={showRefractory}
                          onChange={(e) => setShowRefractory(e.target.checked)}
                        />
                        Highlight refractory zones
                      </label>
                    </div>
                    <button
                      type="button"
                      onClick={() =>
                        downloadSimulationCsv(
                          result,
                          `neurobridge_lif_${params.duration}ms.csv`
                        )
                      }
                      className="inline-flex items-center gap-1.5 rounded-lg border border-neuro-border bg-neuro-canvas px-3 py-1.5 font-semibold text-neuro-blue hover:bg-blue-50"
                    >
                      <Download className="h-3.5 w-3.5" /> Export CSV
                    </button>
                  </div>
                  <VoltageTraceChart
                    trace={result}
                    showPhases={showPhases}
                    showRefractory={showRefractory}
                    timeCursor={cursorTime}
                  />
                  <SpikeRasterChart trace={result} />
                </div>

                {/* Observations vs Theory */}
                <div className="grid gap-4 md:grid-cols-2">
                  <div className="neuro-card border-l-4 border-l-neuro-blue p-5 text-sm leading-relaxed text-neuro-muted">
                    <h3 className="mb-2 font-bold text-neuro-navy">
                      Calculated Observations
                    </h3>
                    {result.metrics.spike_count === 0 ? (
                      <p>
                        No spikes generated. Injected current ({params.I_inj.toFixed(2)} nA) is below rheobase ({result.metrics.rheobase_current_na.toFixed(2)} nA). Membrane asymptotically approaches{" "}
                        <strong>{result.metrics.asymptotic_potential_mv.toFixed(2)} mV</strong>.
                      </p>
                    ) : (
                      <p>
                        Confirmed <strong>{result.metrics.spike_count} spikes</strong> at{" "}
                        <strong>{result.metrics.firing_rate_hz.toFixed(1)} Hz</strong> (mean ISI:{" "}
                        <strong>{result.metrics.mean_isi_ms.toFixed(2)} ms</strong>), bounded below the theoretical refractory ceiling of{" "}
                        <strong>{result.metrics.max_theoretical_frequency_hz?.toFixed(1)} Hz</strong>.
                      </p>
                    )}
                  </div>
                  <div className="neuro-card border-l-4 border-l-neuro-violet p-5 text-sm leading-relaxed text-neuro-muted">
                    <h3 className="mb-2 font-bold text-neuro-navy">
                      Biophysical Explanation
                    </h3>
                    <p>
                      Steady-state Ohm&apos;s law deflection is ΔV = Rₘ · I_inj ={" "}
                      <strong>{(params.R_m * params.I_inj).toFixed(1)} mV</strong> against a threshold barrier of{" "}
                      <strong>{(params.V_thresh - params.V_rest).toFixed(1)} mV</strong>. Exceeding threshold triggers an all-or-none peak followed by absolute refractory clamping at {params.V_reset.toFixed(1)} mV.
                    </p>
                  </div>
                </div>
              </>
            )
          )}
        </div>
      </div>
    </div>
  );
}
