"use client";

import { BookOpen, GraduationCap, Layers, Users } from "lucide-react";
import { PageHeader } from "@/components/ui/Primitives";

const REFERENCES = [
  "Gerstner, W., & Kistler, W. M. (2002). Spiking Neuron Models: Single Neurons, Populations, Plasticity. Cambridge University Press.",
  "Dayan, P., & Abbott, L. F. (2001). Theoretical Neuroscience: Computational and Mathematical Modeling of Neural Systems. MIT Press.",
  "Kandel, E. R., Schwartz, J. H., & Jessell, T. M. (2013). Principles of Neural Science (5th ed.). McGraw-Hill.",
  "Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current. The Journal of Physiology, 117(4), 500–544.",
  "McCulloch, W. S., & Pitts, W. (1943). A logical calculus of ideas immanent in nervous activity. Bulletin of Mathematical Biophysics, 5(4), 115–133.",
  "Rosenblatt, F. (1958). The perceptron: a probabilistic model for information storage. Psychological Review, 65(6), 386–408.",
];

export default function AboutPage() {
  return (
    <div className="space-y-8">
      <PageHeader
        badge="Academic Documentation"
        title="About NeuroBridge AI"
        subtitle="Academic context, dual-stack architecture (original Streamlit + modern Next.js/FastAPI), team attribution placeholders, and computational neuroscience references."
      />

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="neuro-card p-6">
          <div className="mb-3 flex items-center gap-2 text-neuro-blue">
            <GraduationCap className="h-5 w-5" />
            <h2 className="text-lg font-bold text-neuro-navy">Academic Context</h2>
          </div>
          <dl className="space-y-2 text-sm text-neuro-muted">
            <div>
              <dt className="inline font-semibold text-neuro-ink">Course: </dt>
              <dd className="inline">Biology for Engineering (Semester 3, 2026–2027)</dd>
            </div>
            <div>
              <dt className="inline font-semibold text-neuro-ink">Platform: </dt>
              <dd className="inline">100% Software-Based Computational Neuroscience Lab</dd>
            </div>
            <div>
              <dt className="inline font-semibold text-neuro-ink">Version: </dt>
              <dd className="inline">v2.1.0 (MIT License)</dd>
            </div>
          </dl>
        </div>

        <div className="neuro-card p-6">
          <div className="mb-3 flex items-center gap-2 text-neuro-violet">
            <Layers className="h-5 w-5" />
            <h2 className="text-lg font-bold text-neuro-navy">Dual Application Architecture</h2>
          </div>
          <ul className="list-disc space-y-1.5 pl-5 text-sm text-neuro-muted">
            <li>
              <strong className="text-neuro-ink">Original Streamlit Edition:</strong>{" "}
              Preserved intact at the repository root (<code>app.py</code>, <code>simulation/</code>, <code>modules/</code>).
            </li>
            <li>
              <strong className="text-neuro-ink">Modern Web Frontend:</strong> Next.js, React, TypeScript, Tailwind CSS, Framer Motion, Plotly.js (Vercel-ready).
            </li>
            <li>
              <strong className="text-neuro-ink">Edge Backend API:</strong> FastAPI + Pydantic v2 on Cloudflare Python Workers via <code>workers.asgi</code>.
            </li>
          </ul>
        </div>

        <div className="neuro-card p-6">
          <div className="mb-3 flex items-center gap-2 text-neuro-indigo">
            <Users className="h-5 w-5" />
            <h2 className="text-lg font-bold text-neuro-navy">Project Team (Placeholders)</h2>
          </div>
          <ul className="space-y-2 text-sm text-neuro-muted">
            <li>
              <strong className="text-neuro-ink">[Student Author 1 Name]</strong> — LIF Numerical Engine &amp; Validation
            </li>
            <li>
              <strong className="text-neuro-ink">[Student Author 2 Name]</strong> — Frontend Architecture &amp; Plotly Visualizations
            </li>
            <li>
              <strong className="text-neuro-ink">[Student Author 3 Name]</strong> — Biological Morphology &amp; SVG Explorer
            </li>
            <li>
              <strong className="text-neuro-ink">[Student Author 4 Name]</strong> — Bio-AI Perceptron, QA &amp; Documentation
            </li>
          </ul>
        </div>

        <div className="neuro-card p-6">
          <div className="mb-3 flex items-center gap-2 text-neuro-emerald">
            <BookOpen className="h-5 w-5" />
            <h2 className="text-lg font-bold text-neuro-navy">Peer-Reviewed References</h2>
          </div>
          <ol className="list-decimal space-y-2 pl-5 text-xs leading-relaxed text-neuro-muted">
            {REFERENCES.map((ref) => (
              <li key={ref}>{ref}</li>
            ))}
          </ol>
        </div>
      </div>

      <div className="rounded-xl border border-amber-200 bg-amber-50/80 p-5 text-xs leading-relaxed text-amber-900">
        <strong>Scientific Limitations:</strong> NeuroBridge AI implements a single-compartment
        point-neuron Leaky Integrate-and-Fire (LIF) model with phenomenological threshold reset and
        exponential relative refractory recovery. It does not solve 4-variable Hodgkin–Huxley
        channel kinetics, multi-compartment dendritic cable equations, or recurrent spiking networks.
      </div>
    </div>
  );
}
