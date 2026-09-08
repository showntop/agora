import { NextResponse } from "next/server";
import { analyze, AnalyzeError } from "@/lib/analysis/analyze";
import { clientKey, rateLimit } from "@/lib/rate-limit";
import { AnalyzeRequestSchema } from "@/lib/schema";

export const runtime = "nodejs";
export const maxDuration = 60;

export async function POST(request: Request) {
  const limited = rateLimit(clientKey(request));
  if (!limited.ok) {
    return NextResponse.json(
      { error: `请求太密，请 ${limited.retryAfter} 秒后再试。` },
      { status: 429 },
    );
  }

  let body: unknown;
  try {
    body = await request.json();
  } catch {
    return NextResponse.json({ error: "请求不是合法 JSON。" }, { status: 400 });
  }

  const parsed = AnalyzeRequestSchema.safeParse(body);
  if (!parsed.success) {
    const issue = parsed.error.issues[0];
    const path = String(issue?.path[0] ?? "");
    const message =
      path === "idea"
        ? "先写你想做的事"
        : path === "materials"
          ? "至少贴一条原始材料"
          : issue?.message ?? "输入不完整。";
    return NextResponse.json({ error: message }, { status: 400 });
  }

  try {
    const report = await analyze(parsed.data);
    return NextResponse.json({ report });
  } catch (error) {
    if (error instanceof AnalyzeError) {
      const status = error.code === "missing_key" ? 503 : error.code === "timeout" ? 504 : 502;
      return NextResponse.json({ error: error.message, code: error.code }, { status });
    }
    return NextResponse.json({ error: "分析没完成。输入还在，可以重试。" }, { status: 500 });
  }
}
