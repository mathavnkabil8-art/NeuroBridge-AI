"use client";

import { useEffect, useRef } from "react";
import type { Config, Data, Layout } from "plotly.js-dist-min";

interface PlotlyChartProps {
  data: Data[];
  layout: Partial<Layout>;
  config?: Partial<Config>;
  height?: number;
  className?: string;
}

export function PlotlyChart({
  data,
  layout,
  config,
  height = 380,
  className = "",
}: PlotlyChartProps) {
  const containerRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    let active = true;
    let plotlyModule: typeof import("plotly.js-dist-min") | null = null;
    const node = containerRef.current;

    const renderPlot = async () => {
      if (!node) return;
      const mod = await import("plotly.js-dist-min");
      if (!active || !containerRef.current) return;
      plotlyModule = mod;
      const Plotly = (mod as unknown as { default?: typeof mod }).default || mod;

      await Plotly.react(
        containerRef.current,
        data,
        {
          autosize: true,
          paper_bgcolor: "#FFFFFF",
          plot_bgcolor: "#FFFFFF",
          font: {
            family: "Inter, system-ui, -apple-system, sans-serif",
            color: "#17243A",
            size: 12,
          },
          ...layout,
        },
        {
          responsive: true,
          displaylogo: false,
          modeBarButtonsToRemove: ["lasso2d", "select2d"],
          ...config,
        }
      );
    };

    renderPlot();

    const handleResize = () => {
      if (!containerRef.current || !plotlyModule) return;
      const Plotly =
        (plotlyModule as unknown as { default?: typeof plotlyModule }).default ||
        plotlyModule;
      Plotly.Plots.resize(containerRef.current);
    };

    window.addEventListener("resize", handleResize);
    return () => {
      active = false;
      window.removeEventListener("resize", handleResize);
      if (node && plotlyModule) {
        const Plotly =
          (plotlyModule as unknown as { default?: typeof plotlyModule }).default ||
          plotlyModule;
        Plotly.purge(node);
      }
    };
  }, [data, layout, config]);

  return (
    <div
      ref={containerRef}
      style={{ height: `${height}px` }}
      className={`w-full overflow-hidden rounded-xl ${className}`}
    />
  );
}
