"use client";

import { useCallback, useEffect, useState } from "react";
import type {
  MissionProgress,
  SavedSessionRun,
  SimulationTraceResponse,
} from "@/types/neurobridge";

const RUNS_KEY = "neurobridge_session_runs_v1";
const MISSIONS_KEY = "neurobridge_missions_v1";
const MAX_SAVED_RUNS = 20;

const DEFAULT_MISSIONS: MissionProgress = {
  rheobase: false,
  recovery: false,
  fi_curve: false,
  bio_ai: false,
};

export function useSessionRuns() {
  const [runs, setRuns] = useState<SavedSessionRun[]>([]);
  const [hydrated, setHydrated] = useState(false);

  useEffect(() => {
    try {
      const raw = window.localStorage.getItem(RUNS_KEY);
      if (raw) {
        const parsed = JSON.parse(raw) as SavedSessionRun[];
        if (Array.isArray(parsed)) setRuns(parsed);
      }
    } catch {
      // ignore corrupted storage
    } finally {
      setHydrated(true);
    }
  }, []);

  const saveRun = useCallback(
    (name: string, lab: string, trace: SimulationTraceResponse) => {
      const entry: SavedSessionRun = {
        id: `${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
        name,
        lab,
        timestamp: new Date().toISOString(),
        trace,
      };
      setRuns((prev) => {
        const next = [entry, ...prev].slice(0, MAX_SAVED_RUNS);
        try {
          window.localStorage.setItem(RUNS_KEY, JSON.stringify(next));
        } catch {
          // quota exceeded — keep in memory
        }
        return next;
      });
      return entry;
    },
    []
  );

  const clearRuns = useCallback(() => {
    setRuns([]);
    try {
      window.localStorage.removeItem(RUNS_KEY);
    } catch {
      // ignore
    }
  }, []);

  return { runs, hydrated, saveRun, clearRuns };
}

export function useMissionProgress() {
  const [progress, setProgress] = useState<MissionProgress>(DEFAULT_MISSIONS);
  const [hydrated, setHydrated] = useState(false);

  useEffect(() => {
    try {
      const raw = window.localStorage.getItem(MISSIONS_KEY);
      if (raw) {
        setProgress({ ...DEFAULT_MISSIONS, ...JSON.parse(raw) });
      }
    } catch {
      // ignore
    } finally {
      setHydrated(true);
    }
  }, []);

  const markComplete = useCallback(
    (mission: keyof MissionProgress, completed = true) => {
      setProgress((prev) => {
        const next = { ...prev, [mission]: completed };
        try {
          window.localStorage.setItem(MISSIONS_KEY, JSON.stringify(next));
        } catch {
          // ignore
        }
        return next;
      });
    },
    []
  );

  const resetMissions = useCallback(() => {
    setProgress(DEFAULT_MISSIONS);
    try {
      window.localStorage.removeItem(MISSIONS_KEY);
    } catch {
      // ignore
    }
  }, []);

  const completedCount = Object.values(progress).filter(Boolean).length;
  return { progress, hydrated, completedCount, markComplete, resetMissions };
}
