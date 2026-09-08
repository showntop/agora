import { ReportSchema, type AnalyzeRequest, type Claim, type Report } from "../schema";

const BANNED = [
  "值得做",
  "不值得做",
  "一定能赚",
  "一定赚钱",
  "商业机会成立",
  "建议立刻开工",
];

export function sanitizeReport(raw: unknown, request: AnalyzeRequest): Report {
  const parsed = ReportSchema.parse(raw);
  const ids = new Set(request.materials.map((m) => m.id));

  const facts: Claim[] = [];
  const demoted: Claim[] = [];

  for (const fact of parsed.facts) {
    const validIds = fact.sourceIds.filter((id) => ids.has(id));
    if (validIds.length === 0) {
      demoted.push({ ...fact, sourceIds: [] });
      continue;
    }
    facts.push({ ...fact, sourceIds: validIds });
  }

  const inferences = [...parsed.inferences, ...demoted].map((item) => ({
    ...item,
    sourceIds: item.sourceIds.filter((id) => ids.has(id)),
  }));

  const counterEvidence = parsed.counterEvidence.map((item) => ({
    ...item,
    sourceIds: item.sourceIds.filter((id) => ids.has(id)),
  }));

  const evidenceStatus =
    facts.length === 0 || parsed.unknowns.length + parsed.gaps.length >= 3
      ? "insufficient"
      : parsed.evidenceStatus;

  return {
    ...parsed,
    facts,
    inferences,
    counterEvidence,
    evidenceStatus,
    hypothesis: stripBanned(parsed.hypothesis),
    plan: stripBanned(parsed.plan),
  };
}

export function stripBanned(text: string): string {
  return BANNED.reduce((acc, word) => acc.replaceAll(word, "尚不能下结论"), text);
}

export function reportToMarkdown(idea: string, report: Report): string {
  const bullets = (items: { text: string; sourceIds?: string[] }[]) =>
    items.length
      ? items
          .map((item) => {
            const cite = item.sourceIds?.length ? ` [${item.sourceIds.join(", ")}]` : "";
            return `- ${item.text}${cite}`;
          })
          .join("\n")
      : "- （本栏为空）";

  return [
    `# 需求卡`,
    ``,
    `## 想法`,
    ``,
    idea,
    ``,
    `## 复述`,
    ``,
    report.ideaRestatement,
    ``,
    `## 事实`,
    ``,
    bullets(report.facts),
    ``,
    `## 反证`,
    ``,
    bullets(report.counterEvidence),
    ``,
    `## 推断`,
    ``,
    bullets(report.inferences),
    ``,
    `## 未知`,
    ``,
    report.unknowns.length
      ? report.unknowns.map((item) => `- ${item.text}（${item.why}）`).join("\n")
      : "- （本栏为空）",
    ``,
    `## 缺口`,
    ``,
    report.gaps.length ? report.gaps.map((g) => `- ${g}`).join("\n") : "- （本栏为空）",
    ``,
    `## 机会假设`,
    ``,
    report.hypothesis,
    ``,
    `## 七天验证计划`,
    ``,
    report.plan,
    ``,
    `证据状态：${report.evidenceStatus === "insufficient" ? "不足" : "可检查"}`,
    ``,
  ].join("\n");
}
