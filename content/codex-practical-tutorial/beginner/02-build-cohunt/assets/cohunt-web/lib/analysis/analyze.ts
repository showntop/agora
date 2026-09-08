import type { AnalyzeRequest, Report } from "../schema";
import { mockReport } from "./examples";
import { ANALYZE_PROMPT } from "./prompt";
import { sanitizeReport } from "./validate";

const TIMEOUT_MS = 45_000;

export function loadPrompt(): string {
  return ANALYZE_PROMPT;
}

export async function analyze(request: AnalyzeRequest): Promise<Report> {
  if (process.env.COHUNT_MOCK === "1") {
    return sanitizeReport(mockReport(request), request);
  }

  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) {
    throw new AnalyzeError("missing_key", "还没有配置模型密钥。本地可设 OPENAI_API_KEY，或用 COHUNT_MOCK=1 看界面。");
  }

  const baseUrl = (process.env.OPENAI_BASE_URL ?? "https://api.openai.com/v1").replace(/\/$/, "");
  const model = process.env.OPENAI_MODEL ?? "gpt-4o-mini";
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);

  try {
    const response = await fetch(`${baseUrl}/chat/completions`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${apiKey}`,
        "Content-Type": "application/json",
      },
      signal: controller.signal,
      body: JSON.stringify({
        model,
        temperature: 0.2,
        response_format: { type: "json_object" },
        messages: [
          { role: "system", content: loadPrompt() },
          { role: "user", content: JSON.stringify(request) },
        ],
      }),
    });

    if (!response.ok) {
      throw new AnalyzeError("upstream", `模型接口返回 ${response.status}。输入还在，可以重试。`);
    }

    const payload = (await response.json()) as {
      choices?: { message?: { content?: string } }[];
      usage?: { prompt_tokens?: number; completion_tokens?: number };
    };
    const content = payload.choices?.[0]?.message?.content;
    if (!content) {
      throw new AnalyzeError("empty", "模型没有返回可解析的内容。");
    }

    const parsed = JSON.parse(content) as unknown;
    const report = sanitizeReport(parsed, request);
    console.info(
      JSON.stringify({
        event: "cohunt.analyze",
        tokens: payload.usage ?? null,
        facts: report.facts.length,
        status: report.evidenceStatus,
      }),
    );
    return report;
  } catch (error) {
    if (error instanceof AnalyzeError) throw error;
    if (error instanceof SyntaxError) {
      throw new AnalyzeError("invalid_json", "模型输出无法校验。可以重试一次。");
    }
    if (error instanceof Error && error.name === "AbortError") {
      throw new AnalyzeError("timeout", "分析超时。输入还在，可以重试。");
    }
    throw new AnalyzeError("unknown", "分析没完成。输入还在，可以重试。");
  } finally {
    clearTimeout(timer);
  }
}

export class AnalyzeError extends Error {
  constructor(
    readonly code: string,
    message: string,
  ) {
    super(message);
    this.name = "AnalyzeError";
  }
}
