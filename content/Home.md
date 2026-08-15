---
cssclasses:
  - home-board
---

# 🏠

## 📍 我的待办

> 每张卡片是一个选题。点卡片跳到对应文件，改 frontmatter 的 `status`，保存，watcher 自动接下一步。

```dataviewjs
// 按选题（目录）聚合，取每个选题最靠后的 status
const STAGE_ORDER = ["ideas","idea","research","research_done","proposed","confirmed","outlines_ready","drafting","draft","review","scheduled","published","archived"];
const rank = s => { const i = STAGE_ORDER.indexOf(s); return i < 0 ? -1 : i; };

const META = {
  ideas:         {emoji:"💡", label:"待 review 选题", color:"#94a3b8", target:"idea.md", next:"改 status 为 research"},
  idea:          {emoji:"💡", label:"待 review 选题", color:"#94a3b8", target:"idea.md", next:"改 status 为 research"},
  research:      {emoji:"🔍", label:"信息采集中", color:"#3b82f6", target:"research.md", next:"后台跑，等通知"},
  research_done: {emoji:"📝", label:"该出 proposal", color:"#8b5cf6", target:"research.md", next:"对话里说「出 proposal」"},
  proposed:      {emoji:"👀", label:"待 review 提案", color:"#f59e0b", target:"proposal.md", next:"改 status 为 confirmed"},
  confirmed:     {emoji:"📋", label:"生成大纲中", color:"#06b6d4", target:"outlines.md", next:"后台跑，等通知"},
  outlines_ready:{emoji:"📋", label:"待选大纲", color:"#06b6d4", target:"outlines.md", next:"选 1 版 → 改 status 为 drafting"},
  drafting:      {emoji:"✍️", label:"写正文", color:"#f97316", target:"drafts/v1.md", next:"写完改 status 为 review"},
  draft:         {emoji:"✍️", label:"写正文", color:"#f97316", target:"drafts/v1.md", next:"写完改 status 为 review"},
  review:        {emoji:"🔄", label:"改写中", color:"#0ea5e9", target:"drafts/v1.md", next:"后台跑，等通知"},
  scheduled:     {emoji:"📢", label:"待发布", color:"#ec4899", target:"published", next:"发布后改 status 为 published"},
  published:     {emoji:"📊", label:"回填数据", color:"#10b981", target:"published", next:"agora.py sync-metrics"},
};

// 收集每个选题（目录）的文件，算最靠后 status。title 固定从 idea.md 取（避免 published 文件带后缀）
const slugs = {};
dv.pages().where(p => p.file.path && p.file.path.contains("content/") && !p.file.path.contains("_inbox")).forEach(p => {
  // path 形如 "content/llmack-vs-langchain/idea.md" 或 ".../drafts/v1.md"
  const parts = p.file.path.split("/");
  if (parts.length < 3) return;
  const slug = parts[1];
  const fname = parts[parts.length - 1];
  const status = String(p.status || "");
  if (!status) return;
  const cur = slugs[slug];
  if (!cur) {
    slugs[slug] = {status, title: slug, ideaTitle: fname === "idea.md" ? (p.title || slug) : null};
  } else {
    if (rank(status) > rank(cur.status)) cur.status = status;
    if (fname === "idea.md" && p.title) cur.ideaTitle = p.title;
  }
});
// 用 idea.md 的 title 作为显示名（最干净）
Object.values(slugs).forEach(s => { if (s.ideaTitle) s.title = s.ideaTitle; });

// 待办 = 需要你做的（wait_user 阶段），过滤掉后台跑和已完成
const TODO_STAGES = ["ideas","idea","research_done","proposed","outlines_ready","drafting","draft","scheduled","published"];
const cards = Object.keys(slugs)
  .filter(s => TODO_STAGES.includes(slugs[s].status))
  .map(s => ({slug: s, ...slugs[s], ...META[slugs[s].status]}))
  .sort((a,b) => a.label.localeCompare(b.label));

if (cards.length === 0) {
  dv.paragraph("🎉 **没有待办**，后台该跑的在跑。");
} else {
  const html = cards.map(c => {
    const fileRef = c.slug + "/" + c.target.replace(/\.md$/, "");
    return `
    <div style="border:1px solid ${c.color}; border-left:6px solid ${c.color}; border-radius:8px; padding:12px 16px; margin:8px 0; background:var(--background-secondary);">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
        <div style="flex:1; min-width:0;">
          <div style="font-weight:600; font-size:1.05em; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">${c.emoji} ${c.title}</div>
          <div style="font-size:0.85em; opacity:0.85; margin-top:4px;">${c.label} · ${c.next}</div>
        </div>
        <a class="internal-link" data-href="${fileRef}" href="${fileRef}" style="background:${c.color}; color:white; padding:6px 14px; border-radius:6px; text-decoration:none; font-size:0.85em; white-space:nowrap;">详情 →</a>
      </div>
    </div>`;
  }).join("");
  dv.paragraph(`<div style="display:grid; grid-template-columns:repeat(auto-fill,minmax(380px,1fr)); gap:8px;">${html}</div>`);
}
```

---

## 🔥 今日热点（候选信号）

```dataview
TABLE WITHOUT ID
  link(file.link, file.name) AS "原始信号清单"
FROM "content/_inbox"
WHERE startswith(file.name, "_candidates_raw")
SORT file.name DESC
LIMIT 3
```

> 想看今天抓到什么选题信号，点上面最新的。对话里说「今天看选题」让 Agent 打分出候选，或「选 N」选定。

---

## 📊 最近发布

```dataview
TABLE WITHOUT ID
  link(file.link, title) AS "已发布文章",
  platform AS "平台",
  published_at AS "发布日期"
FROM "content"
WHERE contains(file.folder, "/published") AND status = "published"
SORT published_at DESC
LIMIT 5
```

---

> **怎么推进**：点待办里的选题 → 改 frontmatter 的 `status` → 保存 → 后台 watcher 自动接手。
> **status 流转**：`research`（跑信息）/ `confirmed`（跑大纲）/ `review`（跑改写）/ `archived`（否决）
> 规则：[[brain/watcher-contract]] · 后台：[[_inbox/watcher.log]] · RSS：[[_inbox/feed-health]]
