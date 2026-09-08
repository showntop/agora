import assert from "node:assert/strict";
import { test } from "node:test";
import { ADVERSARIAL, EXAMPLE, mockReport } from "./examples";
import { reportToMarkdown, sanitizeReport, stripBanned } from "./validate";

test("drops facts that cite missing materials", () => {
  const report = sanitizeReport(
    {
      ideaRestatement: "机会发现",
      facts: [{ text: "编造的用户访谈", sourceIds: ["S99"] }],
      inferences: [],
      unknowns: [{ text: "第一用户是谁", why: "材料没说" }],
      counterEvidence: [],
      gaps: ["缺真人问询"],
      hypothesis: "如果判断比灵感列表更缺，这份卡可能有用",
      plan: "五人看卡选下一步",
      evidenceStatus: "sufficient",
    },
    EXAMPLE,
  );

  assert.equal(report.facts.length, 0);
  assert.equal(report.inferences[0]?.text, "编造的用户访谈");
  assert.equal(report.evidenceStatus, "insufficient");
});

test("strips business verdicts", () => {
  assert.equal(stripBanned("这个方向值得做，建议立刻开工"), "这个方向尚不能下结论，尚不能下结论");
});

test("example mock keeps S1 as a fact and S3 as counter-evidence", () => {
  const report = sanitizeReport(mockReport(EXAMPLE), EXAMPLE);
  assert.ok(report.facts.some((f) => f.sourceIds.includes("S1")));
  assert.ok(report.counterEvidence.some((f) => f.sourceIds.includes("S3")));
  assert.match(reportToMarkdown(EXAMPLE.idea, report), /S1/);
});

test("chatter mock is insufficient", () => {
  const report = sanitizeReport(mockReport(ADVERSARIAL.chatter), ADVERSARIAL.chatter);
  assert.equal(report.evidenceStatus, "insufficient");
  assert.equal(report.facts.length, 0);
});
