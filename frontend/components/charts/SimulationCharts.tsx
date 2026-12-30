"use client";

import type { Data, Layout, Shape, Annotations } from "plotly.js-dist-min";
import { PlotlyChart } from "./PlotlyChart";
import type {
  ArtificialNeuronResult,
  FICurveData,
  SimulationTraceResponse,
} from "@/types/neurobridge";

export function VoltageTraceChart({
  trace,
  title,
  height = 410,
  showPhases = true,
  showRefractory = true,
  timeCursor,
}: {
  trace: SimulationTraceResponse;
  title?: string;
  height?: number;
  showPhases?: boolean;
  showRefractory?: boolean;
  timeCursor?: number | null;
}) {
  const vRest = Number(trace.parameters.V_rest ?? -70);
  const vThresh = Number(trace.parameters.V_thresh ?? -55);
  const vReset = Number(trace.parameters.V_reset ?? -70);
  const tRef = Number(trace.parameters.t_ref ?? 3);
  const tauM = Number(trace.parameters.tau_m ?? 20);
  const dt = Number(trace.parameters.dt ?? 0.1);
  const duration = Number(trace.parameters.duration ?? 150);
  const spikePeak = Number(trace.parameters.spike_peak ?? 30);
  const enableRel = Boolean(trace.parameters.enable_relative_refractory);

  const data: Data[] = [
    {
      x: trace.time,
      y: trace.voltage,
      type: "scatter",
      mode: "lines",
      name: "Membrane Potential Vₘ(t)",
      line: { color: "#2563EB", width: 2.3 },
      hovertemplate: "Time: %{x:.2f} ms<br>Vₘ: %{y:.2f} mV<extra></extra>",
    },
  ];

  if (enableRel) {
    data.push({
      x: trace.time,
      y: trace.effective_threshold,
      type: "scatter",
      mode: "lines",
      name: "Effective Threshold",
      line: { color: "#D97706", width: 1.8, dash: "dash" },
      hovertemplate: "Time: %{x:.2f} ms<br>V_th: %{y:.2f} mV<extra></extra>",
    });
  }

  if (trace.spike_times.length > 0) {
    data.push({
      x: trace.spike_times,
      y: trace.spike_times.map(() => spikePeak),
      type: "scatter",
      mode: "markers",
      name: `Spikes (${trace.metrics.spike_count})`,
      marker: {
        symbol: "diamond",
        size: 8.5,
        color: "#7C3AED",
        line: { color: "#FFFFFF", width: 1.3 },
      },
      hovertemplate: "Spike Event<br>t = %{x:.2f} ms<extra></extra>",
    });
  }

  const shapes: Partial<Shape>[] = [
    {
      type: "line",
      x0: 0,
      x1: duration,
      y0: vRest,
      y1: vRest,
      line: { color: "#64748B", width: 1.3, dash: "dot" },
    },
  ];

  if (!enableRel) {
    shapes.push({
      type: "line",
      x0: 0,
      x1: duration,
      y0: vThresh,
      y1: vThresh,
      line: { color: "#D97706", width: 1.7, dash: "dash" },
    });
  }

  if (showRefractory && trace.spike_times.length > 0) {
    trace.spike_times.forEach((tSpk) => {
      shapes.push({
        type: "rect",
        x0: tSpk,
        x1: Math.min(tSpk + tRef, duration),
        y0: vRest - 10,
        y1: spikePeak + 10,
        fillcolor: "rgba(220, 38, 38, 0.08)",
        line: { width: 0 },
        layer: "below",
      });
    });
  }

  if (typeof timeCursor === "number") {
    shapes.push({
      type: "line",
      x0: timeCursor,
      x1: timeCursor,
      y0: vRest - 10,
      y1: spikePeak + 10,
      line: { color: "#D97706", width: 2.2, dash: "dot" },
    });
  }

  const annotations: Partial<Annotations>[] = [];
  if (showPhases) {
    if (trace.metrics.spike_count > 0) {
      const firstSpk = trace.spike_times[0];
      annotations.push(
        {
          x: 0,
          y: vRest,
          text: "1. Resting",
          showarrow: true,
          arrowhead: 2,
          ax: 22,
          ay: 26,
          font: { size: 10, color: "#0EA5E9" },
          arrowcolor: "#0EA5E9",
        },
        {
          x: Math.max(0, firstSpk - tauM * 0.4),
          y: (vRest + vThresh) / 2,
          text: "2. Depolarization",
          showarrow: true,
          arrowhead: 2,
          ax: -34,
          ay: -24,
          font: { size: 10, color: "#2563EB" },
          arrowcolor: "#2563EB",
        },
        {
          x: firstSpk,
          y: spikePeak,
          text: `3. Peak (+${spikePeak} mV)`,
          showarrow: true,
          arrowhead: 2,
          ax: 0,
          ay: -26,
          font: { size: 10, color: "#DC2626" },
          arrowcolor: "#DC2626",
        },
        {
          x: Math.min(firstSpk + dt * 2, duration),
          y: vReset,
          text: "4. Reset",
          showarrow: true,
          arrowhead: 2,
          ax: 28,
          ay: 22,
          font: { size: 10, color: "#7C3AED" },
          arrowcolor: "#7C3AED",
        },
        {
          x: Math.min(firstSpk + tRef, duration),
          y: vReset + 2,
          text: "5. Refractory",
          showarrow: true,
          arrowhead: 2,
          ax: 46,
          ay: -18,
          font: { size: 10, color: "#16A34A" },
          arrowcolor: "#16A34A",
        }
      );
    } else {
      annotations.push({
        x: duration * 0.72,
        y: Math.min(trace.metrics.asymptotic_potential_mv, vThresh - 0.5),
        text: "Subthreshold Asymptote (No Spike)",
        showarrow: true,
        arrowhead: 2,
        ax: 0,
        ay: -28,
        font: { size: 10, color: "#D97706" },
        arrowcolor: "#D97706",
      });
    }
  }

  const layout: Partial<Layout> = {
    title: {
      text:
        title ||
        `Membrane Potential — ${trace.metrics.spike_count} Spikes (${trace.metrics.firing_rate_hz.toFixed(1)} Hz)`,
      font: { size: 15, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: {
      title: { text: "Time (ms)" },
      gridcolor: "#E2E8F0",
      range: [0, duration],
    },
    yaxis: {
      title: { text: "Membrane Potential (mV)" },
      gridcolor: "#E2E8F0",
      range: [vRest - 10, spikePeak + 12],
    },
    legend: {
      orientation: "h",
      y: 1.12,
      x: 1,
      xanchor: "right",
      font: { size: 11 },
    },
    shapes,
    annotations,
    margin: { l: 58, r: 24, t: 66, b: 48 },
    hovermode: "closest",
  };

  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function SpikeRasterChart({
  trace,
  height = 170,
}: {
  trace: SimulationTraceResponse;
  height?: number;
}) {
  const duration = Number(trace.parameters.duration ?? 150);
  const data: Data[] = trace.spike_times.map((tSpk) => ({
    x: [tSpk, tSpk],
    y: [0, 1],
    type: "scatter",
    mode: "lines",
    line: { color: "#16A34A", width: 2.6 },
    showlegend: false,
    hovertemplate: `Spike at ${tSpk.toFixed(2)} ms<extra></extra>`,
  }));

  const layout: Partial<Layout> = {
    title: {
      text: `Spike Raster Train — ${trace.metrics.spike_count} Events`,
      font: { size: 14, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: {
      title: { text: "Time (ms)" },
      gridcolor: "#E2E8F0",
      range: [0, duration],
    },
    yaxis: {
      showticklabels: false,
      range: [-0.2, 1.2],
      gridcolor: "#F1F5F9",
    },
    annotations:
      trace.spike_times.length === 0
        ? [
            {
              text: "No action potentials fired (Subthreshold regime)",
              xref: "paper",
              yref: "paper",
              x: 0.5,
              y: 0.5,
              showarrow: false,
              font: { color: "#64748B", size: 13 },
            },
          ]
        : [],
    margin: { l: 42, r: 20, t: 44, b: 42 },
  };

  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function OverlayComparisonChart({
  traceA,
  traceB,
  labelA,
  labelB,
  height = 360,
}: {
  traceA: { time: number[]; voltage: number[] };
  traceB: { time: number[]; voltage: number[] };
  labelA: string;
  labelB: string;
  height?: number;
}) {
  const data: Data[] = [
    {
      x: traceA.time,
      y: traceA.voltage,
      type: "scatter",
      mode: "lines",
      name: labelA,
      line: { color: "#0EA5E9", width: 2.1 },
    },
    {
      x: traceB.time,
      y: traceB.voltage,
      type: "scatter",
      mode: "lines",
      name: labelB,
      line: { color: "#7C3AED", width: 2.0, dash: "dot" },
    },
  ];
  const layout: Partial<Layout> = {
    title: {
      text: "Side-by-Side Waveform Overlay",
      font: { size: 15, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: { title: { text: "Time (ms)" }, gridcolor: "#E2E8F0" },
    yaxis: { title: { text: "Membrane Potential (mV)" }, gridcolor: "#E2E8F0" },
    legend: { orientation: "h", y: 1.12, x: 1, xanchor: "right" },
    margin: { l: 58, r: 24, t: 62, b: 48 },
  };
  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function ActivationCurveChart({
  result,
  height = 320,
}: {
  result: ArtificialNeuronResult;
  height?: number;
}) {
  const data: Data[] = [
    {
      x: result.curve_z,
      y: result.curve_y,
      type: "scatter",
      mode: "lines",
      name: result.activation_name,
      line: { color: "#4F46E5", width: 2.6 },
      hovertemplate: "z = %{x:.2f}<br>y = %{y:.4f}<extra></extra>",
    },
    {
      x: [result.weighted_sum_z],
      y: [result.output_y],
      type: "scatter",
      mode: "markers",
      name: `Operating Point (${result.weighted_sum_z.toFixed(2)}, ${result.output_y.toFixed(3)})`,
      marker: {
        color: "#DC2626",
        size: 13,
        symbol: "star",
        line: { color: "#FFFFFF", width: 1.4 },
      },
    },
  ];
  const layout: Partial<Layout> = {
    title: {
      text: `Activation Response — ${result.activation_name}`,
      font: { size: 14, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: { title: { text: "Net Linear Sum z = Σ(wᵢ · xᵢ) + b" }, gridcolor: "#E2E8F0" },
    yaxis: { title: { text: "Output y = f(z)" }, gridcolor: "#E2E8F0" },
    shapes: [
      {
        type: "line",
        x0: result.weighted_sum_z,
        x1: result.weighted_sum_z,
        y0: Math.min(...result.curve_y) - 0.1,
        y1: Math.max(...result.curve_y) + 0.1,
        line: { color: "#D97706", width: 1.3, dash: "dash" },
      },
    ],
    legend: { orientation: "h", y: 1.15, x: 1, xanchor: "right", font: { size: 10 } },
    margin: { l: 55, r: 22, t: 62, b: 46 },
  };
  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function InputContributionsChart({
  result,
  height = 240,
}: {
  result: ArtificialNeuronResult;
  height?: number;
}) {
  const labels = result.inputs.map(
    (x, i) => `x${i + 1}·w${i + 1} (${x.toFixed(1)}×${result.weights[i].toFixed(1)})`
  );
  labels.push(`Bias b (${result.bias.toFixed(1)})`);
  const values = [...result.contributions, result.bias];

  const data: Data[] = [
    {
      x: values,
      y: labels,
      type: "bar",
      orientation: "h",
      marker: {
        color: values.map((v) => (v >= 0 ? "#2563EB" : "#DC2626")),
      },
      hovertemplate: "%{y}<br>Contribution: %{x:.3f}<extra></extra>",
    },
  ];
  const layout: Partial<Layout> = {
    title: {
      text: `Weighted Contributions — Total z = ${result.weighted_sum_z.toFixed(2)}`,
      font: { size: 14, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: { title: { text: "Contribution to z" }, gridcolor: "#E2E8F0" },
    margin: { l: 135, r: 22, t: 48, b: 40 },
  };
  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function FiCurveChart({
  fi,
  height = 370,
}: {
  fi: FICurveData;
  height?: number;
}) {
  const data: Data[] = [
    {
      x: fi.currents_na,
      y: fi.firing_rates_hz,
      type: "scatter",
      mode: "lines+markers",
      name: "Firing Frequency (Hz)",
      line: { color: "#D97706", width: 2.8 },
      marker: { size: 8, color: "#2563EB", line: { color: "#FFFFFF", width: 1.5 } },
      hovertemplate: "I = %{x:.2f} nA<br>f = %{y:.1f} Hz<extra></extra>",
    },
  ];
  const layout: Partial<Layout> = {
    title: {
      text: "Empirical Frequency–Current (f–I) Response Curve",
      font: { size: 15, color: "#0F1E3A" },
      x: 0.02,
    },
    xaxis: { title: { text: "Injected Current I_inj (nA)" }, gridcolor: "#E2E8F0" },
    yaxis: { title: { text: "Firing Frequency (Hz)" }, gridcolor: "#E2E8F0" },
    shapes: [
      {
        type: "line",
        x0: fi.rheobase_na,
        x1: fi.rheobase_na,
        y0: 0,
        y1: fi.refractory_ceiling_hz,
        line: { color: "#2563EB", width: 1.7, dash: "dash" },
      },
      {
        type: "line",
        x0: Math.min(...fi.currents_na),
        x1: Math.max(...fi.currents_na),
        y0: fi.refractory_ceiling_hz,
        y1: fi.refractory_ceiling_hz,
        line: { color: "#DC2626", width: 1.5, dash: "dot" },
      },
    ],
    annotations: [
      {
        x: fi.rheobase_na,
        y: fi.refractory_ceiling_hz * 0.55,
        text: `Rheobase (${fi.rheobase_na.toFixed(2)} nA)`,
        showarrow: false,
        xanchor: "left",
        xshift: 8,
        font: { color: "#2563EB", size: 11 },
      },
      {
        x: Math.max(...fi.currents_na),
        y: fi.refractory_ceiling_hz,
        text: `Ceiling (${fi.refractory_ceiling_hz.toFixed(1)} Hz)`,
        showarrow: false,
        xanchor: "right",
        yanchor: "bottom",
        font: { color: "#DC2626", size: 11 },
      },
    ],
    margin: { l: 58, r: 24, t: 54, b: 48 },
  };
  return <PlotlyChart data={data} layout={layout} height={height} />;
}

export function BarMetricChart({
  labels,
  values,
  title,
  yLabel,
  color = "#2563EB",
  height = 290,
}: {
  labels: string[];
  values: number[];
  title: string;
  yLabel: string;
  color?: string;
  height?: number;
}) {
  const data: Data[] = [
    {
      x: labels,
      y: values,
      type: "bar",
      marker: { color, line: { color: "#FFFFFF", width: 1 } },
      text: values.map((v) => `${v}`),
      textposition: "auto",
    },
  ];
  const layout: Partial<Layout> = {
    title: { text: title, font: { size: 14, color: "#0F1E3A" }, x: 0.02 },
    yaxis: { title: { text: yLabel }, gridcolor: "#E2E8F0" },
    xaxis: { gridcolor: "#F1F5F9" },
    margin: { l: 52, r: 18, t: 48, b: 42 },
  };
  return <PlotlyChart data={data} layout={layout} height={height} />;
}
