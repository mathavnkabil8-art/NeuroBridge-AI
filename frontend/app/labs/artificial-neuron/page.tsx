"use client";

import { useCallback, useEffect, useState } from "react";
import { AlertTriangle, Zap } from "lucide-react";
import { api } from "@/lib/api";
import {
  ActivationCurveChart,
  InputContributionsChart,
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
  ArtificialNeuronRequest,
  ArtificialNeuronResponse,
} from "@/types/neurobridge";

const ACTIVATIONS: ArtificialNeuronRequest["activation_name"][] = [
  "Sigmoid (Logistic)",
  "Step (Binary Threshold)",
  "ReLU (Rectified Linear)",
  "Tanh (Hyperbolic Tangent)",
  "Linear (Identity)",
];

export default function ArtificialNeuronPage() {
  const [bioI, setBioI] = useState(2.4);
  const [bioThresh, setBioThresh] = useState(-55);
  const [bioTRef, setBioTRef] = useState(3.0);

  const [inputs, setInputs] = useState([1.2, -0.8, 2.0]);
  const [weights, setWeights] = useState([0.8, 1.5, -0.5]);
  const [bias, setBias] = useState(0.5);
  const [activation, setActivation] =
    useState<ArtificialNeuronRequest["activation_name"]>("Sigmoid (Logistic)");

  const [res, setRes] = useState<ArtificialNeuronResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const compare = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const out = await api.runArtificialNeuron({
        weights,
        inputs,
        bias,
        activation_name: activation,
        bio_I_inj: bioI,
        bio_V_thresh: bioThresh,
        bio_t_ref: bioTRef,
        bio_duration: 120,
        bio_dt: 0.1,
      });
      setRes(out);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Comparison request failed.");
    } finally {
      setLoading(false);
    }
  }, [activation, bias, bioI, bioTRef, bioThresh, inputs, weights]);

  useEffect(() => {
    compare();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const updateArr = (
    setter: React.Dispatch<React.SetStateAction<number[]>>,
    index: number,
    value: number
  ) => {
    setter((prev) => prev.map((v, i) => (i === index ? value : v)));
  };

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 4 · Bio-AI Comparison Arena"
        title="Biological vs. Artificial Neuron"
        subtitle="Execute both a continuous temporal Leaky Integrate-and-Fire neuron and a static Perceptron unit synchronously to compare spike dynamics against scalar rate-coded activations."
        actions={
          <button
            type="button"
            disabled={loading}
            onClick={compare}
            className="neuro-btn-primary"
          >
            <Zap className="h-4 w-4" /> Compare in Real Time
          </button>
        }
      />

      {error && <ErrorBanner message={error} onRetry={compare} />}

      <div className="grid gap-6 lg:grid-cols-2">
        {/* Biological Panel */}
        <div className="neuro-card space-y-5 border-t-4 border-t-neuro-blue p-6">
          <div>
            <h2 className="text-lg font-extrabold text-neuro-blue">
              Biological Neuron (LIF)
            </h2>
            <p className="text-xs text-neuro-muted">
              Continuous Temporal Dynamical System
            </p>
          </div>
          <div className="space-y-3.5">
            <SliderField
              label="Injected Current (I_inj)"
              value={bioI}
              min={0}
              max={6}
              step={0.2}
              unit="nA"
              onChange={setBioI}
            />
            <SliderField
              label="Threshold (V_thresh)"
              value={bioThresh}
              min={-65}
              max={-45}
              step={1}
              unit="mV"
              onChange={setBioThresh}
            />
            <SliderField
              label="Refractory (t_ref)"
              value={bioTRef}
              min={1}
              max={8}
              step={0.5}
              unit="ms"
              onChange={setBioTRef}
            />
          </div>
          {res && (
            <>
              <div className="grid grid-cols-3 gap-2.5">
                <MetricCard
                  label="Current"
                  value={`${bioI.toFixed(1)} nA`}
                  accent="text-neuro-blue"
                />
                <MetricCard
                  label="Spikes"
                  value={res.biological.metrics.spike_count}
                  accent="text-neuro-emerald"
                />
                <MetricCard
                  label="Rate"
                  value={`${res.biological.metrics.firing_rate_hz.toFixed(1)} Hz`}
                  accent="text-neuro-amber"
                />
              </div>
              <VoltageTraceChart
                trace={res.biological}
                title={`LIF Voltage — ${res.biological.metrics.spike_count} Spikes`}
                height={310}
                showPhases={false}
              />
            </>
          )}
        </div>

        {/* Artificial Panel */}
        <div className="neuro-card space-y-5 border-t-4 border-t-neuro-violet p-6">
          <div>
            <h2 className="text-lg font-extrabold text-neuro-violet">
              Artificial Neuron (Perceptron)
            </h2>
            <p className="text-xs text-neuro-muted">
              Static Mathematical Function: z = Σ(wᵢ · xᵢ) + b, y = f(z)
            </p>
          </div>
          <div className="grid gap-3 sm:grid-cols-2">
            <div>
              <label className="mb-1 block text-xs font-semibold text-neuro-ink">
                Activation Function f(z)
              </label>
              <select
                value={activation}
                onChange={(e) =>
                  setActivation(
                    e.target.value as ArtificialNeuronRequest["activation_name"]
                  )
                }
                className="neuro-input"
              >
                {ACTIVATIONS.map((name) => (
                  <option key={name} value={name}>
                    {name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="mb-1 block text-xs font-semibold text-neuro-ink">
                Bias (b)
              </label>
              <input
                type="number"
                step={0.2}
                value={bias}
                onChange={(e) => setBias(parseFloat(e.target.value) || 0)}
                className="neuro-input font-mono"
              />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div className="space-y-2">
              <div className="text-[11px] font-bold uppercase text-neuro-muted">
                Inputs (xᵢ)
              </div>
              {inputs.map((val, i) => (
                <div key={`x-${i}`} className="flex items-center gap-2">
                  <span className="w-6 font-mono text-xs font-semibold">
                    x{i + 1}
                  </span>
                  <input
                    type="number"
                    step={0.2}
                    value={val}
                    onChange={(e) =>
                      updateArr(setInputs, i, parseFloat(e.target.value) || 0)
                    }
                    className="neuro-input py-1.5 font-mono"
                  />
                </div>
              ))}
            </div>
            <div className="space-y-2">
              <div className="text-[11px] font-bold uppercase text-neuro-muted">
                Weights (wᵢ)
              </div>
              {weights.map((val, i) => (
                <div key={`w-${i}`} className="flex items-center gap-2">
                  <span className="w-6 font-mono text-xs font-semibold">
                    w{i + 1}
                  </span>
                  <input
                    type="number"
                    step={0.2}
                    value={val}
                    onChange={(e) =>
                      updateArr(setWeights, i, parseFloat(e.target.value) || 0)
                    }
                    className="neuro-input py-1.5 font-mono"
                  />
                </div>
              ))}
            </div>
          </div>

          {res && (
            <>
              <div className="grid grid-cols-3 gap-2.5">
                <MetricCard
                  label="Linear Sum z"
                  value={res.artificial.weighted_sum_z.toFixed(3)}
                  accent="text-neuro-ink"
                />
                <MetricCard
                  label="Activation"
                  value={res.artificial.activation_name.split(" ")[0]}
                  accent="text-neuro-violet"
                />
                <MetricCard
                  label="Output y"
                  value={res.artificial.output_y.toFixed(4)}
                  accent="text-neuro-emerald"
                />
              </div>
              <ActivationCurveChart result={res.artificial} height={310} />
            </>
          )}
        </div>
      </div>

      {loading && !res && <LoadingState label="Running Bio-AI comparison…" />}

      {res && (
        <>
          <div className="neuro-card p-5">
            <InputContributionsChart result={res.artificial} />
          </div>

          {/* 7-Domain Comparison Matrix */}
          <div className="neuro-card overflow-hidden p-6">
            <h2 className="mb-4 text-lg font-extrabold text-neuro-navy">
              7-Domain Biological vs. Artificial Analogy Matrix
            </h2>
            <div className="overflow-x-auto">
              <table className="w-full min-w-[680px] text-left text-xs">
                <thead className="border-b border-neuro-border bg-neuro-subtle text-neuro-navy">
                  <tr>
                    <th className="p-3 font-bold">Domain</th>
                    <th className="p-3 font-bold text-neuro-blue">Biological Neuron</th>
                    <th className="p-3 font-bold text-neuro-violet">Artificial Neuron</th>
                    <th className="p-3 font-bold">Analogy Rigor</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-neuro-border">
                  {res.comparison_matrix.map((row) => (
                    <tr key={row.feature} className="align-top">
                      <td className="p-3 font-bold text-neuro-ink">{row.feature}</td>
                      <td className="p-3 text-neuro-muted">{row.biological}</td>
                      <td className="p-3 text-neuro-muted">{row.artificial}</td>
                      <td className="p-3 text-neuro-muted">{row.analogy_quality}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="flex items-start gap-3 rounded-xl border border-amber-200 bg-amber-50/80 p-4 text-xs leading-relaxed text-amber-900">
            <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-neuro-amber" />
            <span>
              <strong>Scientific Non-Equivalence Notice:</strong> Artificial neurons are static, rate-coded mathematical abstractions — not biophysical replicas of living neurons. Biological brains encode information with millisecond spike timing and operate at roughly ~20 W metabolic power across ~86 billion neurons.
            </span>
          </div>
        </>
      )}
    </div>
  );
}
