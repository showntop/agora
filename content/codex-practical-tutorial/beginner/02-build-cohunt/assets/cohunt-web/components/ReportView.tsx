import type { Claim, Material, Report } from "@/lib/schema";

const LANES = {
  fact: { label: "事实", color: "text-fact border-fact" },
  counter: { label: "反证", color: "text-counter border-counter" },
  infer: { label: "推断", color: "text-infer border-infer" },
} as const;

export function ReportView({
  report,
  materials,
  activeSource,
  onSelectSource,
}: {
  report: Report;
  materials: Material[];
  activeSource: string | null;
  onSelectSource: (id: string) => void;
}) {
  const material = materials.find((m) => m.id === activeSource);

  return (
    <div className="space-y-6">
      <p className="text-lg leading-8">{report.ideaRestatement}</p>

      {report.evidenceStatus === "insufficient" && (
        <p className="border-l-2 border-unknown pl-3 text-unknown">
          材料撑不起更强的结论。未知和缺口看下面。
        </p>
      )}

      <Lane title="事实" tone="fact" items={report.facts} onSelectSource={onSelectSource} />
      <Lane title="反证" tone="counter" items={report.counterEvidence} onSelectSource={onSelectSource} />
      <Lane title="推断" tone="infer" items={report.inferences} onSelectSource={onSelectSource} />

      <section>
        <h3 className="font-display text-unknown">未知</h3>
        <ul className="mt-2 space-y-2">
          {report.unknowns.map((item) => (
            <li key={item.text} className="leading-7">
              {item.text}
              <span className="block text-sm text-muted">{item.why}</span>
            </li>
          ))}
        </ul>
      </section>

      <section>
        <h3 className="font-display">缺口</h3>
        <ul className="mt-2 list-disc space-y-1 pl-5 leading-7">
          {report.gaps.map((gap) => (
            <li key={gap}>{gap}</li>
          ))}
        </ul>
      </section>

      <section>
        <h3 className="font-display">机会假设</h3>
        <p className="mt-2 leading-8">{report.hypothesis}</p>
      </section>

      <section>
        <h3 className="font-display">七天验证计划</h3>
        <p className="mt-2 leading-8">{report.plan}</p>
      </section>

      {material && (
        <aside className="border border-copper bg-paper p-4">
          <p className="font-mono text-xs text-copper">{material.id} 原句</p>
          <p className="mt-2 leading-7">{material.text}</p>
          {material.source && (
            <p className="mt-2 break-all font-mono text-xs text-muted">{material.source}</p>
          )}
        </aside>
      )}
    </div>
  );
}

function Lane({
  title,
  tone,
  items,
  onSelectSource,
}: {
  title: string;
  tone: keyof typeof LANES;
  items: Claim[];
  onSelectSource: (id: string) => void;
}) {
  const meta = LANES[tone];
  return (
    <section>
      <h3 className={`font-display ${meta.color.split(" ")[0]}`}>{title}</h3>
      {items.length === 0 ? (
        <p className="mt-2 text-sm text-muted">本栏为空</p>
      ) : (
        <ul className="mt-2 space-y-3">
          {items.map((item) => (
            <li key={item.text} className={`border-l-2 pl-3 leading-7 ${meta.color.split(" ")[1]}`}>
              {item.text}
              <span className="mt-1 flex flex-wrap gap-1">
                {item.sourceIds.map((id) => (
                  <button
                    key={id}
                    type="button"
                    onClick={() => onSelectSource(id)}
                    className="font-mono text-xs text-copper underline-offset-2 hover:underline"
                  >
                    [{id}]
                  </button>
                ))}
              </span>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
