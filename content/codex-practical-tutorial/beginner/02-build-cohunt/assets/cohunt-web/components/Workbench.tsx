"use client";

import { useMemo, useState } from "react";
import { EXAMPLE } from "@/lib/analysis/examples";
import { reportToMarkdown } from "@/lib/analysis/validate";
import { LIMITS, type AnalyzeRequest, type Material, type Report } from "@/lib/schema";
import { ReportView } from "./ReportView";

type Status = "idle" | "loading" | "ready" | "error";

function emptyMaterial(index: number): Material {
  return { id: `S${index}`, text: "", source: "" };
}

export function Workbench({ initial }: { initial?: AnalyzeRequest }) {
  const [idea, setIdea] = useState(initial?.idea ?? "");
  const [materials, setMaterials] = useState<Material[]>(
    initial?.materials ?? [emptyMaterial(1)],
  );
  const [report, setReport] = useState<Report | null>(null);
  const [status, setStatus] = useState<Status>("idle");
  const [error, setError] = useState("");
  const [activeSource, setActiveSource] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);

  const readyToSubmit = idea.trim().length > 0 && materials.some((m) => m.text.trim());
  const payload = useMemo<AnalyzeRequest>(
    () => ({
      idea: idea.trim(),
      materials: materials
        .filter((m) => m.text.trim())
        .map((m, i) => ({
          id: m.id || `S${i + 1}`,
          text: m.text.trim(),
          source: m.source?.trim() || undefined,
        })),
    }),
    [idea, materials],
  );

  async function run() {
    if (!readyToSubmit || status === "loading") return;
    setStatus("loading");
    setError("");
    setCopied(false);
    try {
      const response = await fetch("/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = (await response.json()) as { report?: Report; error?: string };
      if (!response.ok || !data.report) {
        throw new Error(data.error ?? "分析没完成。");
      }
      setReport(data.report);
      setStatus("ready");
      setActiveSource(data.report.facts[0]?.sourceIds[0] ?? null);
    } catch (err) {
      setStatus("error");
      setError(err instanceof Error ? err.message : "分析没完成。输入还在，可以重试。");
    }
  }

  function loadExample() {
    setIdea(EXAMPLE.idea);
    setMaterials(EXAMPLE.materials.map((m) => ({ ...m, source: m.source ?? "" })));
    setReport(null);
    setStatus("idle");
    setError("");
  }

  async function copyReport() {
    if (!report) return;
    await navigator.clipboard.writeText(reportToMarkdown(idea, report));
    setCopied(true);
  }

  return (
    <div className="grid gap-6 lg:grid-cols-[minmax(0,0.95fr)_minmax(0,1.05fr)]">
      <section className="rounded-sm border border-line bg-card p-5 shadow-[0_1px_0_rgba(27,36,48,0.04)]">
        <div className="mb-4 flex items-center justify-between gap-3">
          <h1 className="font-display text-2xl">工作台</h1>
          <button
            type="button"
            onClick={loadExample}
            className="text-sm text-copper underline-offset-4 hover:underline"
          >
            加载示例
          </button>
        </div>

        <label className="block text-sm text-muted" htmlFor="idea">
          你想做的事
        </label>
        <textarea
          id="idea"
          value={idea}
          onChange={(e) => setIdea(e.target.value)}
          maxLength={LIMITS.ideaMax}
          rows={5}
          className="mt-2 w-full resize-y border border-line bg-paper px-3 py-2 text-[17px] leading-7"
          placeholder="一句话说清给谁、解决什么。"
        />
        <p className="mt-1 text-right font-mono text-xs text-muted">
          {idea.length}/{LIMITS.ideaMax}
        </p>

        <div className="mt-6 flex items-center justify-between">
          <h2 className="text-sm text-muted">原始材料</h2>
          {materials.length < LIMITS.materialCountMax && (
            <button
              type="button"
              className="text-sm text-copper underline-offset-4 hover:underline"
              onClick={() => setMaterials((list) => [...list, emptyMaterial(list.length + 1)])}
            >
              再加一条
            </button>
          )}
        </div>

        <ul className="mt-3 space-y-4">
          {materials.map((material, index) => (
            <li
              key={material.id + index}
              className={`border border-line bg-paper p-3 ${
                activeSource === material.id ? "ring-2 ring-copper" : ""
              }`}
            >
              <div className="mb-2 flex items-center justify-between gap-3 font-mono text-xs">
                <span>{material.id || `S${index + 1}`}</span>
                {materials.length > 1 && (
                  <button
                    type="button"
                    className="text-muted hover:text-ink"
                    onClick={() => setMaterials((list) => list.filter((_, i) => i !== index))}
                  >
                    删除
                  </button>
                )}
              </div>
              <input
                value={material.source ?? ""}
                onChange={(e) =>
                  setMaterials((list) =>
                    list.map((item, i) => (i === index ? { ...item, source: e.target.value } : item)),
                  )
                }
                placeholder="来源（可选）"
                className="mb-2 w-full border border-line bg-card px-2 py-1 font-mono text-xs"
              />
              <textarea
                value={material.text}
                onChange={(e) =>
                  setMaterials((list) =>
                    list.map((item, i) => (i === index ? { ...item, text: e.target.value } : item)),
                  )
                }
                maxLength={LIMITS.materialMax}
                rows={4}
                className="w-full resize-y border border-line bg-card px-2 py-2 text-[16px] leading-7"
                placeholder="原话。不要先标事实或推断。"
              />
            </li>
          ))}
        </ul>

        <button
          type="button"
          onClick={run}
          disabled={!readyToSubmit || status === "loading"}
          className="mt-6 w-full bg-ink px-4 py-3 font-display text-paper disabled:cursor-not-allowed disabled:opacity-40"
        >
          {status === "loading" ? "正在对照材料分类" : "开始分析"}
        </button>
        {!readyToSubmit && (
          <p className="mt-2 text-sm text-muted">先写想法，并贴上至少一条材料。</p>
        )}
        {error && <p className="mt-3 text-sm text-counter">{error}</p>}
      </section>

      <section className="min-h-[28rem] rounded-sm border border-line bg-card p-5">
        {report ? (
          <>
            <div className="mb-4 flex items-center justify-between gap-3">
              <h2 className="font-display text-2xl">需求卡</h2>
              <button
                type="button"
                onClick={copyReport}
                className="text-sm text-copper underline-offset-4 hover:underline"
              >
                {copied ? "报告已复制" : "复制报告"}
              </button>
            </div>
            <ReportView
              report={report}
              materials={payload.materials}
              activeSource={activeSource}
              onSelectSource={setActiveSource}
            />
          </>
        ) : (
          <EmptyReport loading={status === "loading"} />
        )}
      </section>
    </div>
  );
}

function EmptyReport({ loading }: { loading: boolean }) {
  return (
    <div className="flex h-full min-h-[24rem] flex-col justify-between">
      <p className="max-w-sm text-lg leading-8 text-muted">
        {loading
          ? "正在对照材料分类，不会替你宣布值不值得做。"
          : "还没有报告。加载示例，或贴上至少一条材料。"}
      </p>
      <p className="font-mono text-xs tracking-[0.2em] text-line">FACT / INFER / UNKNOWN</p>
    </div>
  );
}
