export interface HealthResponse {
  status: string;
  service: string;
  version: string;
  runtime: string;
  simulation_engine: string;
  stateless: boolean;
}

export interface LabSummary {
  id: string;
  title: string;
  short_title: string;
  description: string;
  category: string;
  route: string;
  endpoint: string | null;
  accent: string;
  learning_objectives: string[];
}

export interface LabsListResponse {
  labs: LabSummary[];
  count: number;
}

export interface ParamBound {
  min: number;
  max: number;
  step: number;
  unit: string;
}

export interface PresetConfig {
  V_rest: number;
  V_thresh: number;
  V_reset: number;
  tau_m: number;
  R_m: number;
  I_inj: number;
  t_ref: number;
  duration: number;
  dt: number;
  description: string;
}

export interface AnatomyRegion {
  name: string;
  title: string;
  biological_function: string;
  transmission_role: string;
  student_explanation: string;
  educational_fact: string;
  order: number;
  color: string;
}

export interface SignalStage {
  stage: number;
  title: string;
  color: string;
  region: string;
  description: string;
}

export interface DigitalTwinState {
  code: string;
  label: string;
  v_m: number;
  v_thresh: number;
  i_inj: number;
  spike_count: number;
  color: string;
  description: string;
}

export interface ComparisonDomain {
  feature: string;
  biological: string;
  artificial: string;
  analogy_quality: string;
}

export interface LabDetailResponse {
  lab: LabSummary;
  defaults: Record<string, number | boolean>;
  param_bounds: Record<string, ParamBound>;
  presets?: Record<string, PresetConfig> | null;
  anatomy?: Record<string, AnatomyRegion> | null;
  signal_path?: string[] | null;
  signal_stages?: SignalStage[] | null;
  digital_twin_states?: DigitalTwinState[] | null;
  comparison_matrix?: ComparisonDomain[] | null;
  activation_functions?: string[] | null;
}

export interface SimulationMetrics {
  spike_count: number;
  firing_rate_hz: number;
  max_theoretical_frequency_hz: number | null;
  rheobase_current_na: number;
  asymptotic_potential_mv: number;
  mean_voltage_mv: number;
  min_voltage_mv: number;
  max_voltage_mv: number;
  peak_voltage_mv: number;
  time_to_peak_ms: number | null;
  inter_spike_intervals_ms: number[];
  mean_isi_ms: number;
  isi_std_ms: number;
  is_suprathreshold: boolean;
  spike_detected: boolean;
  step_count: number;
}

export interface SimulationTraceResponse {
  parameters: Record<string, number | boolean>;
  time: number[];
  voltage: number[];
  is_spike: boolean[];
  is_refractory: boolean[];
  spike_times: number[];
  effective_threshold: number[];
  input_current: number[];
  metrics: SimulationMetrics;
}

export interface ActionPotentialRequest {
  V_rest: number;
  V_thresh: number;
  V_reset: number;
  tau_m: number;
  R_m: number;
  I_inj: number;
  t_ref: number;
  duration: number;
  dt: number;
  spike_peak?: number;
  enable_relative_refractory?: boolean;
  rel_ref_decay?: number;
  rel_ref_elevation?: number;
}

export interface RefractoryPeriodRequest {
  mode: "comparison" | "relative";
  I_inj: number;
  duration: number;
  tau_m?: number;
  R_m?: number;
  V_rest?: number;
  V_thresh?: number;
  V_reset?: number;
  dt?: number;
  t_ref_a?: number;
  t_ref_b?: number;
  t_ref_relative?: number;
  rel_ref_decay?: number;
  rel_ref_elevation?: number;
}

export interface RefractoryComparisonSummary {
  spike_difference: number;
  frequency_difference_hz: number;
  percent_reduction: number;
  ceiling_a_hz: number;
  ceiling_b_hz: number;
}

export interface RefractoryPeriodResponse {
  mode: "comparison" | "relative";
  scenario_a?: SimulationTraceResponse | null;
  scenario_b?: SimulationTraceResponse | null;
  comparison?: RefractoryComparisonSummary | null;
  relative_trace?: SimulationTraceResponse | null;
  peak_threshold_mv?: number | null;
}

export interface ArtificialNeuronRequest {
  weights: number[];
  inputs: number[];
  bias: number;
  activation_name:
    | "Sigmoid (Logistic)"
    | "Step (Binary Threshold)"
    | "ReLU (Rectified Linear)"
    | "Tanh (Hyperbolic Tangent)"
    | "Linear (Identity)";
  z_range?: number;
  bio_I_inj: number;
  bio_V_thresh: number;
  bio_t_ref: number;
  bio_duration?: number;
  bio_dt?: number;
}

export interface ArtificialNeuronResult {
  weights: number[];
  inputs: number[];
  bias: number;
  activation_name: string;
  weighted_sum_z: number;
  output_y: number;
  contributions: number[];
  curve_z: number[];
  curve_y: number[];
}

export interface ArtificialNeuronResponse {
  artificial: ArtificialNeuronResult;
  biological: SimulationTraceResponse;
  comparison_matrix: ComparisonDomain[];
}

export type ExperimentMission = "rheobase" | "recovery" | "fi_curve" | "bio_ai";

export interface NeuronExperimentRequest {
  mission: ExperimentMission;
  I_inj?: number;
  shared_current?: number;
  t_ref_a?: number;
  t_ref_b?: number;
  fi_max_current?: number;
  fi_points?: number;
  bio_current?: number;
  weight?: number;
  bias?: number;
}

export interface FICurveData {
  currents_na: number[];
  spike_counts: number[];
  firing_rates_hz: number[];
  rheobase_na: number;
  refractory_ceiling_hz: number;
}

export interface NeuronExperimentResponse {
  mission: ExperimentMission;
  title: string;
  objective: string;
  verified: boolean;
  summary: string;
  rheobase_trace?: SimulationTraceResponse | null;
  recovery_a?: SimulationTraceResponse | null;
  recovery_b?: SimulationTraceResponse | null;
  fi_curve?: FICurveData | null;
  bio_ai_biological?: SimulationTraceResponse | null;
  bio_ai_artificial?: ArtificialNeuronResult | null;
}

export interface BenchmarkRunItem {
  id: string;
  name: string;
  description: string;
  parameters: Record<string, number | boolean>;
  metrics: SimulationMetrics;
  time: number[];
  voltage: number[];
  spike_times: number[];
}

export interface ResultsResponse {
  source: string;
  note: string;
  runs: BenchmarkRunItem[];
  total_runs: number;
  total_spikes: number;
  average_firing_rate_hz: number;
}

export interface SavedSessionRun {
  id: string;
  name: string;
  lab: string;
  timestamp: string;
  trace: SimulationTraceResponse;
}

export type MissionProgress = Record<ExperimentMission, boolean>;
