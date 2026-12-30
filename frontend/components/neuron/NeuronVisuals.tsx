"use client";

export function InteractiveNeuronSvg({
  activeRegion,
  activeColor = "#2563EB",
  pulseX,
  onSelectRegion,
}: {
  activeRegion: string;
  activeColor?: string;
  pulseX?: number | null;
  onSelectRegion?: (regionKey: string) => void;
}) {
  const is = (key: string) => activeRegion === key;
  const strokeFor = (key: string, base: string, width = 3) => ({
    stroke: is(key) ? activeColor : base,
    strokeWidth: is(key) ? width + 2.5 : width,
    opacity: is(key) ? 1 : 0.65,
    filter: is(key) ? "url(#glow)" : undefined,
    className: onSelectRegion ? "cursor-pointer transition-all duration-300" : "transition-all duration-300",
    onClick: onSelectRegion ? () => onSelectRegion(key) : undefined,
  });

  return (
    <svg
      viewBox="0 0 920 340"
      className="h-auto w-full rounded-xl border border-neuro-border bg-gradient-to-br from-white via-slate-50/60 to-blue-50/40"
      role="img"
      aria-label="Interactive multipolar biological neuron diagram"
    >
      <defs>
        <linearGradient id="somaFill" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stopColor="#60A5FA" />
          <stop offset="100%" stopColor="#2563EB" />
        </linearGradient>
        <linearGradient id="myelinFill" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#4ADE80" />
          <stop offset="100%" stopColor="#16A34A" />
        </linearGradient>
        <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="4" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>

      {/* Signal flow ribbon */}
      <rect x="24" y="18" width="872" height="34" rx="8" fill="#FFFFFF" stroke="#E2E8F0" />
      <text x="40" y="40" fontSize="11" fontWeight="700" fill="#2563EB">
        SIGNAL FLOW:
      </text>
      <text x="128" y="40" fontSize="11" fontWeight="600" fill="#17243A">
        Dendrites → Soma → Axon Hillock → Axon (Myelinated) → Nodes of Ranvier → Terminals → Synapse
      </text>

      {/* Dendrites */}
      <g fill="none" strokeLinecap="round" {...strokeFor("dendrites", "#0EA5E9", 4)}>
        <path d="M180,175 C135,155 110,115 70,90" />
        <path d="M118,125 C105,105 115,82 108,68" />
        <path d="M175,180 C120,175 82,175 45,165" />
        <path d="M105,176 C84,190 66,195 50,198" />
        <path d="M180,190 C135,215 110,255 72,278" />
        <path d="M126,232 C108,242 98,268 88,284" />
      </g>
      <text x="64" y="310" fontSize="11" fontWeight="600" fill="#475569">
        Dendrites
      </text>

      {/* Soma */}
      <circle
        cx="215"
        cy="185"
        r="52"
        fill={is("soma") ? activeColor : "url(#somaFill)"}
        {...strokeFor("soma", "#1D4ED8", 3)}
      />
      <text x="197" y="264" fontSize="11" fontWeight="600" fill="#475569">
        Soma
      </text>

      {/* Nucleus */}
      <circle
        cx="208"
        cy="185"
        r="20"
        fill={is("nucleus") ? activeColor : "#8B5CF6"}
        {...strokeFor("nucleus", "#6D28D9", 2.5)}
      />
      <circle cx="208" cy="185" r="7" fill="#EDE9FE" opacity="0.85" />
      <text x="184" y="122" fontSize="11" fontWeight="600" fill="#475569">
        Nucleus
      </text>

      {/* Axon Hillock */}
      <polygon
        points="262,162 315,176 315,194 262,208"
        fill={is("axon_hillock") ? activeColor : "#F43F5E"}
        {...strokeFor("axon_hillock", "#BE123C", 2)}
      />
      <text x="255" y="232" fontSize="11" fontWeight="600" fill="#475569">
        Axon Hillock
      </text>

      {/* Axon core */}
      <line
        x1="315"
        y1="185"
        x2="710"
        y2="185"
        strokeLinecap="round"
        {...strokeFor("axon", "#F59E0B", 9)}
      />
      <text x="485" y="255" fontSize="11" fontWeight="600" fill="#475569">
        Axon
      </text>

      {/* Myelin Sheath segments */}
      {[335, 455, 575].map((x) => (
        <rect
          key={x}
          x={x}
          y="163"
          width="95"
          height="44"
          rx="16"
          fill={is("myelin_sheath") ? activeColor : "url(#myelinFill)"}
          {...strokeFor("myelin_sheath", "#15803D", 2)}
        />
      ))}
      <text x="462" y="148" fontSize="11" fontWeight="600" fill="#475569">
        Myelin Sheath
      </text>

      {/* Nodes of Ranvier */}
      {[442, 562, 682].map((x) => (
        <line
          key={x}
          x1={x}
          y1="158"
          x2={x}
          y2="212"
          strokeDasharray="4 3"
          {...strokeFor("nodes_of_ranvier", "#06B6D4", 3)}
        />
      ))}
      <text x="515" y="235" fontSize="11" fontWeight="600" fill="#475569">
        Nodes of Ranvier
      </text>

      {/* Axon Terminals */}
      <g fill="none" strokeLinecap="round" {...strokeFor("axon_terminals", "#EC4899", 4)}>
        <path d="M708,185 C742,180 760,132 795,112" />
        <path d="M708,185 C748,185 768,185 802,185" />
        <path d="M708,185 C742,192 760,238 795,258" />
      </g>
      {[112, 185, 258].map((y) => (
        <circle
          key={y}
          cx="800"
          cy={y}
          r="10"
          fill={is("axon_terminals") ? activeColor : "#EC4899"}
          {...strokeFor("axon_terminals", "#BE185D", 2)}
        />
      ))}
      <text x="720" y="300" fontSize="11" fontWeight="600" fill="#475569">
        Axon Terminals
      </text>

      {/* Synapse */}
      <g {...strokeFor("synapse", "#A855F7", 3)}>
        <line x1="825" y1="95" x2="825" y2="275" strokeDasharray="5 5" />
        {[112, 185, 258].map((y) => (
          <circle key={y} cx="852" cy={y} r="9" fill={is("synapse") ? activeColor : "#A855F7"} />
        ))}
      </g>
      <text x="826" y="300" fontSize="11" fontWeight="600" fill="#475569">
        Synapse
      </text>

      {/* Traveling signal pulse */}
      {typeof pulseX === "number" && (
        <g filter="url(#glow)">
          <circle cx={pulseX} cy="185" r="14" fill="#F59E0B" opacity="0.35" />
          <circle cx={pulseX} cy="185" r="7" fill="#FEF3C7" stroke="#D97706" strokeWidth="2.5" />
        </g>
      )}
    </svg>
  );
}
