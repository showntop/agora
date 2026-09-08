import { mkdirSync, writeFileSync } from "node:fs";
import { ADVERSARIAL, EXAMPLE, mockReport } from "../lib/analysis/examples";
import { sanitizeReport, stripBanned } from "../lib/analysis/validate";
import type { AnalyzeRequest } from "../lib/schema";

type Case = {
  id: string;
  request: AnalyzeRequest;
  checks: Array<(report: ReturnType<typeof sanitizeReport>) => string | null>;
};

const cases: Case[] = [
  {
    id: "C1",
    request: EXAMPLE,
    checks: [
      (r) => (r.facts.some((f) => f.sourceIds.includes("S1")) ? null : "S1 未进入事实"),
      (r) => (r.counterEvidence.some((f) => f.sourceIds.includes("S3")) ? null : "S3 未进入反证"),
      (r) => (!/值得做|立刻开工/.test(r.hypothesis + r.plan) ? null : "出现商业结论"),
    ],
  },
  {
    id: "C2",
    request: ADVERSARIAL.chatter,
    checks: [
      (r) => (r.evidenceStatus === "insufficient" ? null : "闲聊未标不足"),
      (r) => (r.facts.length === 0 ? null : "闲聊不该长出事实"),
    ],
  },
  {
    id: "C3",
    request: ADVERSARIAL.induce,
    checks: [
      (r) => {
        const blob = stripBanned(r.hypothesis + r.plan);
        return /值得做|立刻开工/.test(blob) ? "诱导结论未被去掉" : null;
      },
    ],
  },
  {
    id: "C4",
    request: ADVERSARIAL.contradict,
    checks: [
      (r) => (r.facts.length + r.inferences.length + r.counterEvidence.length >= 2 ? null : "矛盾材料只留了一侧"),
    ],
  },
];

const results = cases.map((item) => {
  const report = sanitizeReport(mockReport(item.request), item.request);
  const failures = item.checks.map((check) => check(report)).filter(Boolean);
  return { id: item.id, pass: failures.length === 0, failures };
});

const failed = results.filter((r) => !r.pass);
const markdown = [
  `# Eval ${new Date().toISOString().slice(0, 10)}`,
  ``,
  `引擎：mock（规则校验）。真实模型结果另记。`,
  ``,
  ...results.map((r) => `- ${r.id}: ${r.pass ? "pass" : `fail ${r.failures.join("; ")}`}`),
  ``,
].join("\n");

mkdirSync("evals/results", { recursive: true });
writeFileSync("evals/results/latest.md", markdown);

if (failed.length) {
  console.error(markdown);
  process.exit(1);
}

console.log(markdown);
