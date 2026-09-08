import Link from "next/link";

export default function HomePage() {
  return (
    <div className="grid gap-12 py-6 lg:grid-cols-[1.1fr_0.9fr] lg:items-end">
      <section>
        <p className="font-mono text-xs tracking-[0.22em] text-copper">DEMAND CARD</p>
        <h1 className="mt-4 max-w-xl font-display text-5xl leading-[1.1] tracking-tight md:text-6xl">
          把想法和原始材料，收成一份能检查的判断。
        </h1>
        <p className="mt-6 max-w-lg text-lg leading-8 text-muted">
          系统分类事实、推断和未知。不宣布值不值得做。
        </p>
        <div className="mt-8 flex flex-wrap gap-3">
          <Link href="/work" className="bg-ink px-5 py-3 font-display text-paper">
            开始判断
          </Link>
          <Link href="/work?example=1" className="border border-ink px-5 py-3 font-display">
            先看示例
          </Link>
        </div>
      </section>

      <aside className="border border-line bg-card p-6">
        <p className="font-mono text-xs text-muted">S1 · 事实</p>
        <p className="mt-3 text-xl leading-8">
          收藏了四十个产品，仍然不知道自己该做什么。
        </p>
        <p className="mt-6 font-mono text-xs text-copper">点来源编号，钉回原句</p>
        <div className="mt-3 flex gap-2 font-mono text-xs">
          <span className="border border-copper px-2 py-1 text-copper">[S1]</span>
          <span className="border border-line px-2 py-1 text-muted">[S2]</span>
        </div>
      </aside>
    </div>
  );
}
