import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./hooks/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        neuro: {
          canvas: "#F5F8FC",
          surface: "#FFFFFF",
          subtle: "#EEF3F9",
          border: "#E2E8F0",
          navy: "#0F1E3A",
          ink: "#17243A",
          muted: "#5A6B84",
          blue: "#2563EB",
          indigo: "#4F46E5",
          violet: "#7C3AED",
          sky: "#0EA5E9",
          cyan: "#06B6D4",
          amber: "#D97706",
          emerald: "#16A34A",
          rose: "#DC2626",
        },
      },
      fontFamily: {
        sans: ["Inter", "Segoe UI", "Roboto", "system-ui", "-apple-system", "sans-serif"],
        mono: ["JetBrains Mono", "Cascadia Code", "ui-monospace", "SFMono-Regular", "monospace"],
      },
      boxShadow: {
        card: "0 1px 3px rgba(15, 30, 58, 0.04), 0 4px 16px rgba(15, 30, 58, 0.03)",
        "card-hover": "0 8px 30px rgba(37, 99, 235, 0.10), 0 2px 8px rgba(15, 30, 58, 0.05)",
      },
    },
  },
  plugins: [],
};

export default config;
