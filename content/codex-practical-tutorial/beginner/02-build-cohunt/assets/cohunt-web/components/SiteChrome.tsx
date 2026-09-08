import Link from "next/link";

export function SiteHeader() {
  return (
    <header className="flex items-center justify-between gap-4 border-b border-line px-5 py-4 md:px-8">
      <Link href="/" className="font-display text-xl tracking-tight">
        Cohunt
      </Link>
      <nav className="flex items-center gap-5 text-sm text-muted">
        <Link href="/work" className="hover:text-ink">
          工作台
        </Link>
        <Link href="/docs" className="hover:text-ink">
          开源
        </Link>
        <Link href="/privacy" className="hover:text-ink">
          隐私
        </Link>
      </nav>
    </header>
  );
}

export function SiteFooter() {
  return (
    <footer className="border-t border-line px-5 py-6 text-sm text-muted md:px-8">
      材料只用于这一次分析，不建账号，不存历史。
    </footer>
  );
}
