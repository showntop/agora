import Link from "next/link";

export default function DocsPage() {
  return (
    <article className="max-w-2xl space-y-4 text-lg leading-8">
      <h1 className="font-display text-4xl">开源与本地运行</h1>
      <p>
        Cohunt Web V1 开源。克隆仓库后复制 <code className="font-mono text-base">.env.example</code> 为{" "}
        <code className="font-mono text-base">.env.local</code>，填入 OpenAI-compatible 密钥，然后{" "}
        <code className="font-mono text-base">npm install && npm run dev</code>。
      </p>
      <p>
        只想看界面：<code className="font-mono text-base">COHUNT_MOCK=1 npm run dev</code>。
      </p>
      <p>
        原则：证据优先，不替用户作商业结论，事实必须能点回原句。范围和决策记录在仓库{" "}
        <code className="font-mono text-base">docs/</code>。
      </p>
      <p>
        <Link href="/work" className="text-copper underline-offset-4 hover:underline">
          回到工作台
        </Link>
      </p>
    </article>
  );
}
