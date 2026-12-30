"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import {
  Activity,
  ArrowRight,
  Brain,
  Cpu,
  FlaskConical,
  Layers,
  ShieldCheck,
  Sparkles,
  Timer,
  Zap,
} from "lucide-react";

const FEATURE_HIGHLIGHTS = [
  {
    icon: Zap,
    title: "Real-Time LIF Electrophysiology",
    text: "Forward Euler numerical integration of τₘ · dV/dt = -(V - V_rest) + Rₘ · I_inj executed live on the FastAPI backend.",
    color: "bg-blue-50 text-neuro-blue border-blue-200",
  },
  {
    icon: Timer,
    title: "Refractory Rate Ceilings",
    text: "Controlled dual-scenario comparisons isolating Nav inactivation gates, f_max = 1000 / t_ref, and relative recovery.",
    color: "bg-violet-50 text-neuro-violet border-violet-200",
  },
  {
    icon: Cpu,
    title: "Biological vs. Artificial AI",
    text: "Side-by-side arena contrasting continuous temporal spikes against Perceptron weighted sums and non-linear activations.",
    color: "bg-indigo-50 text-neuro-indigo border-indigo-200",
  },
  {
    icon: FlaskConical,
    title: "Guided Inquiry Studio",
    text: "Four structured virtual missions: Rheobase Discovery, Recovery Limits, Empirical f–I Curves, and Bio-AI Dynamics.",
    color: "bg-amber-50 text-neuro-amber border-amber-200",
  },
];

const ARCHITECTURE_TIERS = [
  {
    tier: "01",
    title: "Next.js Scientific Frontend",
    detail: "React, TypeScript, Tailwind CSS, Framer Motion, and Plotly.js — ready for Vercel.",
  },
  {
    tier: "02",
    title: "FastAPI Edge Controller",
    detail: "Stateless REST API with strict Pydantic v2 validation via Cloudflare Python Workers ASGI.",
  },
  {
    tier: "03",
    title: "Verified Numerical Core",
    detail: "Pure-Python port mathematically equivalent to the original NumPy LIF and Perceptron engine.",
  },
  {
    tier: "04",
    title: "Interactive Visualization",
    detail: "Zoomable waveforms, spike rasters, dynamic SVGs, session history, and CSV export.",
  },
];

export default function LandingPage() {
  return (
    <div className="space-y-16 pb-6">
      {/* Hero */}
      <section className="relative overflow-hidden rounded-3xl border border-neuro-border bg-gradient-to-br from-white via-blue-50/40 to-violet-50/50 px-6 py-14 shadow-card sm:px-12 sm:py-20">
        <div className="pointer-events-none absolute -right-24 -top-24 h-72 w-72 rounded-full bg-blue-400/10 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-24 left-12 h-64 w-64 rounded-full bg-violet-400/10 blur-3xl" />

        <div className="relative grid items-center gap-10 lg:grid-cols-12">
          <motion.div
            initial={{ opacity: 0, y: 18 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.45 }}
            className="lg:col-span-7"
          >
            <span className="neuro-pill mb-5 border-blue-200 bg-white text-neuro-blue shadow-sm">
              <Sparkles className="h-3.5 w-3.5" />
              Virtual Neuroscience Laboratory · v2.1
            </span>
            <h1 className="text-4xl font-extrabold leading-[1.1] tracking-tight text-neuro-navy sm:text-5xl">
              Explore How{" "}
              <span className="bg-gradient-to-r from-neuro-blue via-neuro-indigo to-neuro-violet bg-clip-text text-transparent">
                Biological Neurons
              </span>{" "}
              Bridge to Artificial Intelligence
            </h1>
            <p className="mt-5 max-w-2xl text-base leading-relaxed text-neuro-muted sm:text-lg">
              NeuroBridge AI is an interactive computational neuroscience platform
              that simulates Leaky Integrate-and-Fire membrane dynamics, refractory
              ceilings, and Perceptron computation — powered by FastAPI and Plotly.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/dashboard" className="neuro-btn-primary">
                Launch Virtual Lab
                <ArrowRight className="h-4 w-4" />
              </Link>
              <Link href="/labs" className="neuro-btn-secondary">
                Browse 6 Laboratories
              </Link>
            </div>
            <div className="mt-8 flex flex-wrap items-center gap-6 text-xs font-semibold text-neuro-muted">
              <span className="flex items-center gap-1.5">
                <ShieldCheck className="h-4 w-4 text-neuro-emerald" />
                Verified Equivalent to Original LIF Solver
              </span>
              <span className="flex items-center gap-1.5">
                <Activity className="h-4 w-4 text-neuro-blue" />
                Real Backend Numerical Computation
              </span>
              <span className="flex items-center gap-1.5">
                <Layers className="h-4 w-4 text-neuro-violet" />
                Original Streamlit App Preserved
              </span>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, scale: 0.96 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="lg:col-span-5"
          >
            <div className="neuro-card overflow-hidden p-5">
              <div className="mb-3 flex items-center justify-between border-b border-neuro-border pb-3">
                <span className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-neuro-navy">
                  <Brain className="h-4 w-4 text-neuro-blue" />
                  Core Equation Preview
                </span>
                <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-[10px] font-bold text-neuro-emerald">
                  LIF RC Model
                </span>
              </div>
              <div className="rounded-xl bg-slate-900 p-4 font-mono text-xs leading-relaxed text-blue-100 sm:text-sm">
                <div className="text-slate-400">{"// Forward Euler integration"}</div>
                <div className="mt-1 text-white">
                  τₘ · dV/dt = -(V - V_rest) + Rₘ · I_inj
                </div>
                <div className="mt-3 text-slate-400">{"// Analytical Rheobase"}</div>
                <div className="mt-1 text-sky-300">
                  I_rheo = (V_thresh - V_rest) / Rₘ = 1.50 nA
                </div>
                <div className="mt-3 text-slate-400">{"// Perceptron Comparison"}</div>
                <div className="mt-1 text-violet-300">
                  z = Σ(wᵢ · xᵢ) + b &nbsp;;&nbsp; y = f(z)
                </div>
              </div>
              <div className="mt-4 grid grid-cols-3 gap-2.5 text-center">
                <div className="rounded-xl bg-neuro-subtle p-3">
                  <div className="font-mono text-lg font-extrabold text-neuro-blue">6</div>
                  <div className="text-[11px] font-semibold text-neuro-muted">Lab Modules</div>
                </div>
                <div className="rounded-xl bg-neuro-subtle p-3">
                  <div className="font-mono text-lg font-extrabold text-neuro-violet">9</div>
                  <div className="text-[11px] font-semibold text-neuro-muted">Anatomy Zones</div>
                </div>
                <div className="rounded-xl bg-neuro-subtle p-3">
                  <div className="font-mono text-lg font-extrabold text-neuro-amber">4</div>
                  <div className="text-[11px] font-semibold text-neuro-muted">Missions</div>
                </div>
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Core Capabilities */}
      <section>
        <div className="mb-6">
          <h2 className="text-2xl font-extrabold tracking-tight text-neuro-navy">
            Interactive Scientific Modules
          </h2>
          <p className="mt-1 text-sm text-neuro-muted">
            Every parameter adjustment queries the FastAPI simulation engine and renders live interactive Plotly figures.
          </p>
        </div>
        <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
          {FEATURE_HIGHLIGHTS.map((feat, idx) => {
            const Icon = feat.icon;
            return (
              <motion.div
                key={feat.title}
                initial={{ opacity: 0, y: 14 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.35, delay: idx * 0.05 }}
                className="neuro-card neuro-card-hover p-6"
              >
                <span
                  className={`inline-flex h-10 w-10 items-center justify-center rounded-xl border ${feat.color}`}
                >
                  <Icon className="h-5 w-5" />
                </span>
                <h3 className="mt-4 text-base font-bold text-neuro-navy">
                  {feat.title}
                </h3>
                <p className="mt-2 text-sm leading-relaxed text-neuro-muted">
                  {feat.text}
                </p>
              </motion.div>
            );
          })}
        </div>
      </section>

      {/* Four-tier architecture strip */}
      <section className="neuro-card p-6 sm:p-8">
        <div className="mb-6 flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <h2 className="text-xl font-extrabold tracking-tight text-neuro-navy">
              Four-Tier Full-Stack Architecture
            </h2>
            <p className="mt-1 text-sm text-neuro-muted">
              Preserving the scientific separation of concerns from the original Streamlit system.
            </p>
          </div>
          <Link
            href="/about"
            className="text-sm font-semibold text-neuro-blue hover:underline"
          >
            Read project details →
          </Link>
        </div>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {ARCHITECTURE_TIERS.map((item) => (
            <div
              key={item.tier}
              className="rounded-xl border border-neuro-border bg-neuro-canvas p-4"
            >
              <span className="font-mono text-xs font-bold text-neuro-blue">
                TIER {item.tier}
              </span>
              <h3 className="mt-1.5 text-sm font-bold text-neuro-navy">
                {item.title}
              </h3>
              <p className="mt-1 text-xs leading-relaxed text-neuro-muted">
                {item.detail}
              </p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
