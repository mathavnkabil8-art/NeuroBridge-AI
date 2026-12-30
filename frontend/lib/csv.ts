import type { FICurveData, SimulationTraceResponse } from "@/types/neurobridge";

function triggerDownload(csvContent: string, filename: string) {
  const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.setAttribute("download", filename);
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}

export function downloadSimulationCsv(trace: SimulationTraceResponse, filename: string) {
  const header =
    "time_ms,voltage_mv,is_spike,is_refractory,effective_threshold_mv,input_current_na";
  const rows = trace.time.map((t, i) =>
    [
      t.toFixed(4),
      trace.voltage[i].toFixed(3),
      trace.is_spike[i] ? 1 : 0,
      trace.is_refractory[i] ? 1 : 0,
      trace.effective_threshold[i].toFixed(2),
      trace.input_current[i].toFixed(3),
    ].join(",")
  );
  triggerDownload([header, ...rows].join("\n"), filename);
}

export function downloadFiCurveCsv(fi: FICurveData, filename: string) {
  const header = "injected_current_na,spike_count,firing_rate_hz";
  const rows = fi.currents_na.map(
    (c, i) => `${c.toFixed(3)},${fi.spike_counts[i]},${fi.firing_rates_hz[i].toFixed(2)}`
  );
  triggerDownload([header, ...rows].join("\n"), filename);
}
