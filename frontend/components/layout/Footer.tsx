import Link from "next/link";

export function Footer() {
  return (
    <footer className="mt-16 border-t border-neuro-border bg-white/70">
      <div className="mx-auto flex max-w-7xl flex-col gap-3 px-4 py-6 text-xs text-neuro-muted sm:flex-row sm:items-center sm:justify-between sm:px-6 lg:px-8">
        <div>
          <span className="font-semibold text-neuro-ink">
            NeuroBridge AI — Virtual Neuroscience Laboratory
          </span>{" "}
          · Computational LIF &amp; Artificial Neuron Platform (MIT License)
        </div>
        <div className="flex flex-wrap items-center gap-4">
          <Link href="/dashboard" className="hover:text-neuro-blue">
            Dashboard
          </Link>
          <Link href="/labs" className="hover:text-neuro-blue">
            Laboratories
          </Link>
          <Link href="/results" className="hover:text-neuro-blue">
            Results
          </Link>
          <Link href="/about" className="hover:text-neuro-blue">
            About &amp; References
          </Link>
        </div>
      </div>
    </footer>
  );
}
