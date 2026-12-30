declare module "plotly.js-dist-min" {
  import type { Config, Data, Layout, Root } from "plotly.js";
  export type { Config, Data, Layout, Root, Shape, Annotations } from "plotly.js";
  export function react(
    root: Root,
    data: Data[],
    layout?: Partial<Layout>,
    config?: Partial<Config>
  ): Promise<HTMLElement>;
  export function purge(root: Root): void;
  export const Plots: {
    resize(root: Root): Promise<void> | void;
  };
  const Plotly: {
    react: typeof react;
    purge: typeof purge;
    Plots: typeof Plots;
  };
  export default Plotly;
}
