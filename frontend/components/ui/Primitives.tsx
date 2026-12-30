"use client";

import { motion } from "framer-motion";
import { AlertCircle, Loader2 } from "lucide-react";
import type { ReactNode } from "react";

export function PageHeader({
  badge,
  title,
  subtitle,
  actions,
}: {
  badge?: string;
  title: string;
  subtitle: string;
  actions?: ReactNode;
}) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.35 }}
      className="mb-8 flex flex-col gap-4 rounded-2xl border border-neuro-border bg-gradient-to-br from-white via-white to-blue-50/70 p-6 shadow-card sm:flex-row sm:items-end sm:justify-between sm:p-8"
    >
      <div className="max-w-3xl">
        {badge && (
          <span className="neuro-pill mb-3 border-blue-200 bg-blue-50 text-neuro-blue">
            {badge}
          </span>
        )}
        <h1 className="text-2xl font-extrabold tracking-tight text-neuro-navy sm:text-3xl">
          {title}
        </h1>
        <p className="mt-2 text-sm leading-relaxed text-neuro-muted sm:text-base">
          {subtitle}
        </p>
      </div>
      {actions && <div className="flex flex-wrap gap-2">{actions}</div>}
    </motion.div>
  );
}

export function MetricCard({
  label,
  value,
  subtext,
  accent = "text-neuro-blue",
}: {
  label: string;
  value: string | number;
  subtext?: string;
  accent?: string;
}) {
  return (
    <div className="neuro-card p-4 sm:p-5">
      <div className="text-[11px] font-bold uppercase tracking-wider text-neuro-muted">
        {label}
      </div>
      <div className={`mt-1.5 font-mono text-2xl font-extrabold ${accent}`}>
        {value}
      </div>
      {subtext && (
        <div className="mt-1 text-xs font-medium text-neuro-muted">{subtext}</div>
      )}
    </div>
  );
}

export function SliderField({
  label,
  value,
  min,
  max,
  step,
  unit,
  hint,
  onChange,
}: {
  label: string;
  value: number;
  min: number;
  max: number;
  step: number;
  unit: string;
  hint?: string;
  onChange: (value: number) => void;
}) {
  return (
    <div className="space-y-1.5">
      <div className="flex items-center justify-between gap-2 text-sm">
        <span className="font-medium text-neuro-ink">{label}</span>
        <span className="rounded-md bg-neuro-subtle px-2 py-0.5 font-mono text-xs font-bold text-neuro-blue">
          {value.toFixed(step < 0.1 ? 2 : step < 1 ? 1 : 0)} {unit}
        </span>
      </div>
      <input
        type="range"
        className="neuro-slider"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(parseFloat(e.target.value))}
      />
      {hint && <p className="text-[11px] leading-snug text-neuro-muted">{hint}</p>}
    </div>
  );
}

export function LoadingState({ label = "Running scientific simulation…" }: { label?: string }) {
  return (
    <div className="neuro-card flex flex-col items-center justify-center gap-3 p-12 text-center">
      <Loader2 className="h-7 w-7 animate-spin text-neuro-blue" />
      <p className="text-sm font-medium text-neuro-muted">{label}</p>
    </div>
  );
}

export function ErrorBanner({
  message,
  onRetry,
}: {
  message: string;
  onRetry?: () => void;
}) {
  return (
    <div className="flex flex-col gap-3 rounded-xl border border-red-200 bg-red-50/90 p-4 text-sm text-red-800 sm:flex-row sm:items-center sm:justify-between">
      <div className="flex items-start gap-2.5">
        <AlertCircle className="mt-0.5 h-5 w-5 shrink-0 text-neuro-rose" />
        <span>{message}</span>
      </div>
      {onRetry && (
        <button
          type="button"
          onClick={onRetry}
          className="shrink-0 rounded-lg border border-red-300 bg-white px-3 py-1.5 text-xs font-semibold text-red-700 hover:bg-red-50"
        >
          Retry
        </button>
      )}
    </div>
  );
}
