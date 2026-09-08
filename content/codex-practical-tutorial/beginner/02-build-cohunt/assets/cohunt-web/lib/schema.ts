import { z } from "zod";

export const LIMITS = {
  ideaMax: 2000,
  materialMax: 4000,
  sourceMax: 500,
  materialCountMax: 8,
} as const;

export const MaterialSchema = z.object({
  id: z.string().min(1).max(12),
  text: z.string().min(1).max(LIMITS.materialMax),
  source: z.string().max(LIMITS.sourceMax).optional(),
});

export const AnalyzeRequestSchema = z.object({
  idea: z.string().min(1, "先写你想做的事").max(LIMITS.ideaMax),
  materials: z
    .array(MaterialSchema)
    .min(1, "至少贴一条原始材料")
    .max(LIMITS.materialCountMax),
});

export const ClaimSchema = z.object({
  text: z.string().min(1),
  sourceIds: z.array(z.string()).default([]),
  quote: z.string().optional(),
});

export const UnknownSchema = z.object({
  text: z.string().min(1),
  why: z.string().min(1),
});

export const ReportSchema = z.object({
  ideaRestatement: z.string().min(1),
  facts: z.array(ClaimSchema),
  inferences: z.array(ClaimSchema),
  unknowns: z.array(UnknownSchema),
  counterEvidence: z.array(ClaimSchema),
  gaps: z.array(z.string()),
  hypothesis: z.string().min(1),
  plan: z.string().min(1),
  evidenceStatus: z.enum(["sufficient", "insufficient"]),
});

export type Material = z.infer<typeof MaterialSchema>;
export type AnalyzeRequest = z.infer<typeof AnalyzeRequestSchema>;
export type Claim = z.infer<typeof ClaimSchema>;
export type Report = z.infer<typeof ReportSchema>;
