"use client";

import { useCallback, useEffect, useState } from "react";
import {
  ChevronLeft,
  ChevronRight,
  Pause,
  Play,
  RotateCcw,
} from "lucide-react";
import { api } from "@/lib/api";
import {
  ErrorBanner,
  LoadingState,
  PageHeader,
} from "@/components/ui/Primitives";
import { InteractiveNeuronSvg } from "@/components/neuron/NeuronVisuals";
import type {
  AnatomyRegion,
  DigitalTwinState,
  SignalStage,
} from "@/types/neurobridge";

const STAGE_PULSE_X = [null, 95, 215, 290, 442, 562, 745, 805, 852];

export default function NeuronExplorerPage() {
  const [tab, setTab] = useState<"signal" | "anatomy" | "twin">("signal");
  const [anatomy, setAnatomy] = useState<Record<string, AnatomyRegion>>({});
  const [stages, setStages] = useState<SignalStage[]>([]);
  const [twinStates, setTwinStates] = useState<DigitalTwinState[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [stageIdx, setStageIdx] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [selectedPart, setSelectedPart] = useState("dendrites");
  const [twinIdx, setTwinIdx] = useState(3);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const detail = await api.labDetail("neuron-explorer");
      setAnatomy(detail.anatomy || {});
      setStages(detail.signal_stages || []);
      setTwinStates(detail.digital_twin_states || []);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Failed to load Neuron Explorer metadata."
      );
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  useEffect(() => {
    if (!playing || stages.length === 0) return;
    const timer = setInterval(() => {
      setStageIdx((prev) => {
        if (prev >= stages.length - 1) {
          setPlaying(false);
          return prev;
        }
        return prev + 1;
      });
    }, 850);
    return () => clearInterval(timer);
  }, [playing, stages.length]);

  const partKeys = Object.keys(anatomy);
  const currentPart = anatomy[selectedPart];
  const currentStage = stages[stageIdx];
  const currentTwin = twinStates[twinIdx];
  const partIndex = partKeys.indexOf(selectedPart);

  return (
    <div className="space-y-6">
      <PageHeader
        badge="Module 1 · Morphology & Conduction"
        title="Interactive Biological Neuron Explorer"
        subtitle="Inspect all 9 anatomical regions of a multipolar neuron, step through the 8-stage electrochemical signal conduction sequence, and explore the Neural Digital Twin state model."
      />

      {error && <ErrorBanner message={error} onRetry={load} />}
      {loading ? (
        <LoadingState label="Loading anatomical telemetry from backend…" />
      ) : (
        <>
          {/* Tabs */}
          <div className="flex flex-wrap gap-2">
            {(
              [
                ["signal", "Live Signal Propagation (0–8)"],
                ["anatomy", "9-Region Anatomy Inspector"],
                ["twin", "Neural Digital Twin"],
              ] as const
            ).map(([key, label]) => (
              <button
                key={key}
                type="button"
                onClick={() => setTab(key)}
                className={`rounded-xl px-4 py-2 text-sm font-semibold transition ${
                  tab === key
                    ? "bg-neuro-blue text-white shadow-sm"
                    : "border border-neuro-border bg-white text-neuro-muted hover:text-neuro-ink"
                }`}
              >
                {label}
              </button>
            ))}
          </div>

          {tab === "signal" && currentStage && (
            <div className="grid gap-6 lg:grid-cols-12">
              <div className="neuro-card space-y-4 p-6 lg:col-span-8">
                <div className="flex flex-wrap items-center gap-2">
                  <button
                    type="button"
                    disabled={stageIdx <= 0 || playing}
                    onClick={() => setStageIdx((s) => Math.max(0, s - 1))}
                    className="neuro-btn-secondary px-3 py-2 text-xs"
                  >
                    <ChevronLeft className="h-4 w-4" /> Prev
                  </button>
                  <button
                    type="button"
                    disabled={stageIdx >= stages.length - 1 || playing}
                    onClick={() =>
                      setStageIdx((s) => Math.min(stages.length - 1, s + 1))
                    }
                    className="neuro-btn-secondary px-3 py-2 text-xs"
                  >
                    Next <ChevronRight className="h-4 w-4" />
                  </button>
                  {!playing ? (
                    <button
                      type="button"
                      onClick={() => {
                        if (stageIdx >= stages.length - 1) setStageIdx(0);
                        setPlaying(true);
                      }}
                      className="neuro-btn-primary px-4 py-2 text-xs"
                    >
                      <Play className="h-3.5 w-3.5" /> Run Full Sequence
                    </button>
                  ) : (
                    <button
                      type="button"
                      onClick={() => setPlaying(false)}
                      className="neuro-btn-secondary px-4 py-2 text-xs"
                    >
                      <Pause className="h-3.5 w-3.5" /> Pause
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() => {
                      setPlaying(false);
                      setStageIdx(0);
                    }}
                    className="neuro-btn-secondary px-3 py-2 text-xs"
                  >
                    <RotateCcw className="h-3.5 w-3.5" /> Reset
                  </button>
                </div>

                <InteractiveNeuronSvg
                  activeRegion={currentStage.region}
                  activeColor={currentStage.color}
                  pulseX={STAGE_PULSE_X[stageIdx] ?? null}
                />

                <div className="space-y-1.5">
                  <div className="flex justify-between text-xs font-semibold text-neuro-muted">
                    <span>Conduction Phase Scrubber</span>
                    <span>
                      Stage {stageIdx} of {stages.length - 1}
                    </span>
                  </div>
                  <input
                    type="range"
                    min={0}
                    max={stages.length - 1}
                    step={1}
                    value={stageIdx}
                    onChange={(e) => {
                      setPlaying(false);
                      setStageIdx(Number(e.target.value));
                    }}
                    className="neuro-slider"
                  />
                </div>
              </div>

              <div className="space-y-4 lg:col-span-4">
                <div
                  className="neuro-card p-6"
                  style={{ borderLeft: `4px solid ${currentStage.color}` }}
                >
                  <span
                    className="neuro-pill text-[11px]"
                    style={{
                      color: currentStage.color,
                      borderColor: currentStage.color,
                      backgroundColor: "#F8FAFC",
                    }}
                  >
                    PHASE {currentStage.stage} OF {stages.length - 1}
                  </span>
                  <h2 className="mt-3 text-lg font-extrabold text-neuro-navy">
                    {currentStage.title}
                  </h2>
                  <p className="mt-2 text-sm leading-relaxed text-neuro-muted">
                    {currentStage.description}
                  </p>
                </div>

                <div className="neuro-card p-5">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                    Conduction Sequence
                  </h3>
                  <ol className="mt-3 space-y-1.5 text-xs">
                    {stages.map((st) => (
                      <li key={st.stage}>
                        <button
                          type="button"
                          onClick={() => {
                            setPlaying(false);
                            setStageIdx(st.stage);
                          }}
                          className={`w-full rounded-lg px-2.5 py-1.5 text-left transition ${
                            st.stage === stageIdx
                              ? "bg-blue-50 font-bold text-neuro-blue"
                              : "text-neuro-muted hover:bg-neuro-subtle"
                          }`}
                        >
                          {st.title}
                        </button>
                      </li>
                    ))}
                  </ol>
                </div>
              </div>
            </div>
          )}

          {tab === "anatomy" && currentPart && (
            <div className="grid gap-6 lg:grid-cols-12">
              <div className="neuro-card space-y-4 p-6 lg:col-span-7">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <select
                    value={selectedPart}
                    onChange={(e) => setSelectedPart(e.target.value)}
                    className="neuro-input max-w-sm"
                  >
                    {partKeys.map((k) => (
                      <option key={k} value={k}>
                        {anatomy[k].order}. {anatomy[k].title}
                      </option>
                    ))}
                  </select>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      disabled={partIndex <= 0}
                      onClick={() => setSelectedPart(partKeys[partIndex - 1])}
                      className="neuro-btn-secondary px-3 py-1.5 text-xs"
                    >
                      Prev
                    </button>
                    <span className="text-xs font-semibold text-neuro-muted">
                      {partIndex + 1} / {partKeys.length}
                    </span>
                    <button
                      type="button"
                      disabled={partIndex >= partKeys.length - 1}
                      onClick={() => setSelectedPart(partKeys[partIndex + 1])}
                      className="neuro-btn-secondary px-3 py-1.5 text-xs"
                    >
                      Next
                    </button>
                  </div>
                </div>

                <InteractiveNeuronSvg
                  activeRegion={selectedPart}
                  activeColor={currentPart.color}
                  onSelectRegion={setSelectedPart}
                />
                <p className="text-xs text-neuro-muted">
                  Tip: Click any highlighted region directly on the SVG diagram or use the selector above.
                </p>
              </div>

              <div className="space-y-4 lg:col-span-5">
                <div
                  className="neuro-card space-y-4 p-6"
                  style={{ borderLeft: `4px solid ${currentPart.color}` }}
                >
                  <div>
                    <span className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                      Region #{currentPart.order} of {partKeys.length}
                    </span>
                    <h2 className="mt-1 text-xl font-extrabold text-neuro-navy">
                      {currentPart.title}
                    </h2>
                  </div>
                  <div>
                    <h3 className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                      Biological Function
                    </h3>
                    <p className="mt-1 text-sm leading-relaxed text-neuro-ink">
                      {currentPart.biological_function}
                    </p>
                  </div>
                  <div>
                    <h3 className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                      Role in Signal Transmission
                    </h3>
                    <p className="mt-1 text-sm leading-relaxed text-neuro-ink">
                      {currentPart.transmission_role}
                    </p>
                  </div>
                  <div
                    className="rounded-xl border border-neuro-border bg-neuro-canvas p-4"
                    style={{ borderLeft: `3px solid ${currentPart.color}` }}
                  >
                    <h3 className="text-xs font-bold uppercase tracking-wider text-neuro-muted">
                      Student-Friendly Analogy
                    </h3>
                    <p className="mt-1 text-sm text-neuro-ink">
                      {currentPart.student_explanation}
                    </p>
                  </div>
                </div>

                <div className="neuro-card border-l-4 border-l-neuro-amber p-5">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-neuro-amber">
                    Educational Fast Fact
                  </h3>
                  <p className="mt-1.5 text-sm leading-relaxed text-neuro-ink">
                    {currentPart.educational_fact}
                  </p>
                </div>
              </div>
            </div>
          )}

          {tab === "twin" && currentTwin && (
            <div className="space-y-5">
              <div className="flex flex-wrap gap-2">
                {twinStates.map((st, i) => (
                  <button
                    key={st.code}
                    type="button"
                    onClick={() => setTwinIdx(i)}
                    className={`rounded-xl px-3.5 py-2 text-xs font-semibold transition ${
                      i === twinIdx
                        ? "bg-neuro-indigo text-white shadow-sm"
                        : "border border-neuro-border bg-white text-neuro-muted hover:text-neuro-ink"
                    }`}
                  >
                    {st.label}
                  </button>
                ))}
              </div>
              <div className="grid gap-6 lg:grid-cols-12">
                <div className="neuro-card p-6 lg:col-span-8">
                  <InteractiveNeuronSvg
                    activeRegion={
                      currentTwin.code === "FIRING"
                        ? "axon"
                        : currentTwin.code === "APPROACHING_THRESHOLD"
                        ? "axon_hillock"
                        : currentTwin.code === "RECEIVING_INPUT"
                        ? "dendrites"
                        : "soma"
                    }
                    activeColor={currentTwin.color}
                    pulseX={
                      currentTwin.code === "FIRING"
                        ? 500
                        : currentTwin.code === "APPROACHING_THRESHOLD"
                        ? 290
                        : currentTwin.code === "RECEIVING_INPUT"
                        ? 110
                        : null
                    }
                  />
                </div>
                <div
                  className="neuro-card space-y-4 p-6 lg:col-span-4"
                  style={{ borderLeft: `4px solid ${currentTwin.color}` }}
                >
                  <div>
                    <span className="text-[11px] font-bold uppercase tracking-wider text-neuro-muted">
                      State Emulator
                    </span>
                    <h2 className="mt-1 text-xl font-extrabold text-neuro-navy">
                      {currentTwin.label}
                    </h2>
                    <p className="mt-2 text-sm text-neuro-muted">
                      {currentTwin.description}
                    </p>
                  </div>
                  <div className="grid grid-cols-2 gap-3 text-sm">
                    <div className="rounded-xl bg-neuro-subtle p-3">
                      <div className="text-[10px] font-bold uppercase text-neuro-muted">
                        Vₘ
                      </div>
                      <div className="font-mono text-lg font-bold text-neuro-ink">
                        {currentTwin.v_m.toFixed(1)} mV
                      </div>
                    </div>
                    <div className="rounded-xl bg-neuro-subtle p-3">
                      <div className="text-[10px] font-bold uppercase text-neuro-muted">
                        Threshold
                      </div>
                      <div className="font-mono text-lg font-bold text-neuro-amber">
                        {currentTwin.v_thresh.toFixed(1)} mV
                      </div>
                    </div>
                    <div className="rounded-xl bg-neuro-subtle p-3">
                      <div className="text-[10px] font-bold uppercase text-neuro-muted">
                        Current I_inj
                      </div>
                      <div className="font-mono text-lg font-bold text-neuro-blue">
                        {currentTwin.i_inj.toFixed(1)} nA
                      </div>
                    </div>
                    <div className="rounded-xl bg-neuro-subtle p-3">
                      <div className="text-[10px] font-bold uppercase text-neuro-muted">
                        Spikes
                      </div>
                      <div className="font-mono text-lg font-bold text-neuro-emerald">
                        {currentTwin.spike_count}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
              <p className="text-xs text-neuro-muted">
                Scientific Disclaimer: The Neural Digital Twin is an educational point-neuron state visualization derived from the LIF model, not a clinical brain cell model.
              </p>
            </div>
          )}
        </>
      )}
    </div>
  );
}
