export type SyscallCategory = 'file' | 'process' | 'memory' | 'network' | 'other';

export interface SyscallInfo {
  name: string;
  count: number;
  lines?: number[];
  category: SyscallCategory;
  firstSeenIndex?: number;
}

export interface SyscallStep {
  id: number;
  title: string;
  mode: 'user' | 'kernel' | 'transition';
  description: {
    beginner: string;
    advanced: string;
  };
  registers?: Record<string, string>;
  stack?: string[];
  structures?: Array<{
    name: string;
    fields: Record<string, string>;
  }>;
  animation?: 'fade' | 'slide' | 'pulse';
}

export interface SyscallVisualization {
  syscall: string;
  steps: SyscallStep[];
  summary: string;
}

export interface ParsedCode {
  code: string;
  syscalls: SyscallInfo[];
  totalLines: number;
}

export interface SyscallTraceEvent {
  index: number;
  name: string;
  raw: string;
  timestamp: number | null;
  duration: number | null;
  pid: number | null;
  result: string | null;
}

export interface TraceAnalysisResult {
  id: string;
  summary: Record<string, number>;
  sequence: string[];
  events: SyscallTraceEvent[];
  stdout: string;
  stderr: string;
  source: string;
}
