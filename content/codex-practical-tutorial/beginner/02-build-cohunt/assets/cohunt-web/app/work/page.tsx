import { Workbench } from "@/components/Workbench";
import { EXAMPLE } from "@/lib/analysis/examples";

export default async function WorkPage({
  searchParams,
}: {
  searchParams: Promise<{ example?: string }>;
}) {
  const params = await searchParams;
  return <Workbench initial={params.example === "1" ? EXAMPLE : undefined} />;
}
