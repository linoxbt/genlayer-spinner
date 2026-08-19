import { useEffect, useMemo, useState } from "react";
import { Lottie } from "lottie-react";
import lightAnimation from "../assets/genlayer-spinner-light.json";
import darkAnimation from "../assets/genlayer-spinner-dark.json";

export type GenLayerSpinnerTheme = "light" | "dark" | "auto";

export interface GenLayerSpinnerProps {
  /** Rendered size in CSS pixels (square). Default 64. */
  size?: number;
  /**
   * "light" renders the dark-mark/cobalt-ring variant for light backgrounds,
   * "dark" renders the white-mark variant for dark backgrounds, "auto"
   * follows the viewer's OS color-scheme preference. Default "auto".
   */
  theme?: GenLayerSpinnerTheme;
  /**
   * Loop forever (the default, for indefinite loading states) or play once
   * and hold on the final frame (for a known-duration ~10s load). Because
   * the animation's rings complete whole rotations, the held final frame
   * is the same clean resting pose as frame 0 — no jump-cut either way.
   */
  loop?: boolean;
  /** Accessible label for screen readers. Default "Loading". */
  label?: string;
  className?: string;
}

function useSystemPrefersDark(): boolean {
  const [prefersDark, setPrefersDark] = useState(
    () =>
      typeof window !== "undefined" &&
      window.matchMedia?.("(prefers-color-scheme: dark)").matches,
  );

  useEffect(() => {
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    const handler = (e: MediaQueryListEvent) => setPrefersDark(e.matches);
    mq.addEventListener("change", handler);
    return () => mq.removeEventListener("change", handler);
  }, []);

  return prefersDark;
}

/** GenLayer's Portal-wide loading spinner: a comet-trail Kinetic Cobalt ring
 * orbiting the real GenLayer mark, 10s seamless loop, built from the
 * official brand assets (genlayer.com/brand). */
export function GenLayerSpinner({
  size = 64,
  theme = "auto",
  loop = true,
  label = "Loading",
  className,
}: GenLayerSpinnerProps) {
  const systemPrefersDark = useSystemPrefersDark();
  const resolvedTheme = theme === "auto" ? (systemPrefersDark ? "dark" : "light") : theme;
  const animationData = useMemo(
    () => (resolvedTheme === "dark" ? darkAnimation : lightAnimation),
    [resolvedTheme],
  );

  return (
    <Lottie
      src={animationData}
      loop={loop}
      autoplay
      role="status"
      aria-label={label}
      className={className}
      style={{ width: size, height: size }}
    />
  );
}

export default GenLayerSpinner;
