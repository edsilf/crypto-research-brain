import {
  Bars,
  Callout,
  ColumnSeries,
  Grid,
  Legend,
  LineChart,
  NumberedList,
  Page,
  Properties,
  Section,
  Segmented,
  Status,
  Table,
  TableOfContents,
  Text,
  useState,
} from "grok/canvas";

type Verdict = "ACCEPT" | "SHRINK" | "REJECT" | null;
type CategoryFilter = "All" | "Experimental" | "Standard";
type MethodView = "Verdicts" | "Numbers";

type MethodRow = {
  id: string;
  name: string;
  category: "Experimental" | "Standard";
  use: string;
  stage: string;
  o1: Verdict;
  o2: Verdict;
  o3: Verdict;
  measured: string;
  family: string;
};

type ChartSpec = {
  id: string;
  option: string;
  labels: string[];
  values: number[];
  baseline: number[];
  ceiling: number;
  floor: number;
  kind: "usd" | "index";
  lineLabel: string;
  secLabel: string;
  caption: string;
  hasBaseline: boolean;
};

type BacktestRow = {
  method: string;
  method_id: string;
  kind: string;
  holdout_pass: boolean | null;
  precision: number | null;
  recall: number | null;
  rugs_caught: number | null;
  total_rugs: number | null;
  good_tokens_wrongly_flagged: number | null;
  total_good_tokens: number | null;
  t_stat: number | null;
  trade_count: number | null;
  return: number | null;
  baseline: number | null;
};

type FleetRow = {
  name: string;
  segment: string;
  status: string;
  open: number;
  closed: number;
  equity: number | null;
  ret: number | null;
};

type ClosedTrade = {
  label: string;
  size: number | null;
  gross: number | null;
  net: number | null;
  net2x: number | null;
  exit: string;
};

type OpenTrade = {
  label: string;
  size: number | null;
  gross: number | null;
  net: number | null;
  opened: string;
};

type B07Row = {
  name: string;
  n: string;
  gross: string;
  net_kraken: string;
  net_kraken_t: string;
  net70: string;
  net70_t: string;
};

type PreregRow = {
  id: string;
  name: string;
  o1: Verdict;
  o2: Verdict;
  o3: Verdict;
  note: string;
};

const METHODS: MethodRow[] = __METHODS__;

const VERDICT_SERIES = __VERDICT_SERIES__;

const CHARTS: ChartSpec[] = __CHARTS__;

const BACKTESTS: BacktestRow[] = __BACKTESTS__;

const FLEET: FleetRow[] = __FLEET__;

const CLOSED_TRADES: ClosedTrade[] = __CLOSED__;

const OPEN_TRADES: OpenTrade[] = __OPEN__;

const B07: B07Row[] = __B07__;

const PREREGS: PreregRow[] = __PREREGS__;

const NEXT_TESTS: string[] = __NEXT__;

type MoneyChart = {
  id: string;
  name: string;
  source: "backtest" | "paper";
  family: string;
  labels: string[];
  values: number[];
  baseline: number[];
  hasBaseline: boolean;
  ceiling: number;
  floor: number;
  caption: string;
  trades: number | null;
  smallSample: boolean;
};

type MoneyRow = {
  id: string;
  name: string;
  source: string;
  endUsd: number | null;
  grossUsd: number | null;
  bhUsd: number | null;
  kt1Usd: number | null;
  trades: number | null;
  openTrades: number;
  window: string;
  cost: string;
  smallSample: boolean;
  note: string;
};

type MoneyBar = { label: string; value: number; display: string };
type MoneyGross = { name: string; net: number; gross: number };
type NoMoney = { name: string; reason: string };

const MONEY_CHARTS: MoneyChart[] = __MONEY_CHARTS__;
const MONEY_ROWS: MoneyRow[] = __MONEY_ROWS__;
const MONEY_BARS_BT: MoneyBar[] = __MONEY_BARS_BT__;
const MONEY_BARS_PAPER: MoneyBar[] = __MONEY_BARS_PAPER__;
const MONEY_GROSS: MoneyGross[] = __MONEY_GROSS__;
const MONEY_NONE: NoMoney[] = __MONEY_NONE__;

function pill(v: Verdict) {
  if (!v) return <Status tone="neutral">Pending</Status>;
  if (v === "ACCEPT") return <Status tone="success">Accept</Status>;
  if (v === "SHRINK") return <Status tone="warning">Shrink</Status>;
  return <Status tone="danger">Reject</Status>;
}

function holdoutPill(pass: boolean | null) {
  if (pass === true) return <Status tone="success">Pass</Status>;
  if (pass === false) return <Status tone="danger">Miss</Status>;
  return <Status tone="neutral">—</Status>;
}

function fleetPill(status: string) {
  if (status === "Blocked") return <Status tone="danger">Blocked</Status>;
  if (status === "Open trades") return <Status tone="accent">Open trade</Status>;
  return <Status tone="neutral">Waiting</Status>;
}

function fmtNum(v: number | null, digits = 2): string {
  if (v === null || v === undefined || Number.isNaN(v)) return "—";
  return v.toLocaleString("en-US", { maximumFractionDigits: digits, minimumFractionDigits: digits });
}

function fmtPct(v: number | null, digits = 2): string {
  if (v === null || v === undefined || Number.isNaN(v)) return "—";
  return `${(v * 100).toFixed(digits)}%`;
}

function fmtSignedPct(v: number | null, digits = 2): string {
  if (v === null || v === undefined || Number.isNaN(v)) return "—";
  const sign = v > 0 ? "+" : "";
  return `${sign}${v.toFixed(digits)}%`;
}

function fmtUsd(v: number | null, digits = 2): string {
  if (v === null || v === undefined || Number.isNaN(v)) return "—";
  return `$${v.toLocaleString("en-US", { maximumFractionDigits: digits, minimumFractionDigits: digits })}`;
}

function fmtSignedUsd(v: number | null): string {
  if (v === null || v === undefined || Number.isNaN(v)) return "—";
  const sign = v < 0 ? "-" : v > 0 ? "+" : "";
  return `${sign}$${Math.abs(v).toFixed(2)}`;
}

function formatUsd(value: number): string {
  return `$${value.toLocaleString("en-US", { maximumFractionDigits: 0 })}`;
}

function formatIndex(value: number): string {
  return value.toFixed(1);
}

export default function App() {
  const [category, setCategory] = useState<CategoryFilter>("All");
  const [view, setView] = useState<MethodView>("Verdicts");
  const [chartId, setChartId] = useState<string>(CHARTS[0].id);
  const [moneyGroup, setMoneyGroup] = useState<"Backtests" | "Paper">("Backtests");

  const visible = METHODS.filter((m) => category === "All" || m.category === category);
  const chart = CHARTS.find((c) => c.id === chartId) ?? CHARTS[0];
  const points = chart.labels.map((label, i) => ({ label, value: chart.values[i] }));
  const strategyRows = BACKTESTS.filter((b) => b.kind === "strategy");
  const filterRows = BACKTESTS.filter((b) => b.kind === "filter");

  return (
    <Page
      title="Crypto Methods Scoreboard"
      summary="What works and what doesn't across every crypto method the team tests for the Owner, with the Overseers' verdicts, the measured numbers and the live paper fleet."
      width="wide"
    >
      <Callout lead="As of __ASOF__">
        Nothing is marked as working. All 10 tests in batch 07 failed at the Kraken Pro cost and at the 0.70% floor, and the three Overseers agree. The four timing rules were rejected earlier. The paper fleet has two closed round-number shorts that hit a stop (BTC for -$11.39, SOL for -$9.79) and open XRP and USELESS shorts that are still being marked. The launch-bundle screen's old MELT run is not enough: the live object is different, the DEX money test is blocked, and a forward test is still pending, so it is a courtesy veto only.
      </Callout>

      <TableOfContents
        items={[
          { label: "Hypothetical $ per strategy", id: "money" },
          { label: "Cost rule in force", id: "cost" },
          { label: "Paper fleet", id: "fleet" },
          { label: "Methods", id: "methods" },
          { label: "Verdicts by family", id: "family" },
          { label: "Batch 07 results", id: "b07" },
          { label: "Veto and filter plans", id: "vetoes" },
          { label: "Backtest results", id: "backtests" },
          { label: "Data logging and venues", id: "venues" },
          { label: "Next tests", id: "next" },
        ]}
      />

      <Section
        heading="Hypothetical $ per strategy"
        id="money"
        caption="What a $1,000 starting account would have become in each measured test. Ending dollars in the table are the official reported holdout (or live paper) return. These figures are not a verdict: nothing on this board has cleared the full team bar, and some rows are a small sample, context-only, or at an older cost."
      >
        <Text>
          Each headline chart is that strategy's account in dollars over time, starting from a $1,000 unit. A dot marks a real trade exit when the test has a modest number of fills; when a test has thousands of trades, the line is the official account path and the trades are kept in dashboard/all_trades.csv instead. The dashed line is buy-and-hold over the same official dates, with no interpolated points. Batch 07 paths use the Kraken-primary cost. Earlier tests use the cost labelled on the row. Paper is live forward, and still a small sample.
        </Text>
        <Segmented
          options={[
            { value: "Backtests", label: "Backtests" },
            { value: "Paper", label: "Paper (live)" },
          ]}
          value={moneyGroup}
          onChange={(v) => setMoneyGroup(v as "Backtests" | "Paper")}
        />
        <Legend names={["Strategy", "Buy-and-hold"]} dots />
        <Grid columns={2}>
          {MONEY_CHARTS.filter((c) => (moneyGroup === "Paper" ? c.source === "paper" : c.source === "backtest")).map((c) => (
            <Section key={c.id} heading={c.name} caption={c.caption}>
              <LineChart
                points={c.labels.map((label, i) => ({ label, value: c.values[i] }))}
                ceiling={c.ceiling}
                floor={c.floor}
                labels={[c.smallSample ? "Strategy (small sample)" : "Strategy"]}
                secondary={c.hasBaseline ? { label: "Buy-and-hold", values: c.baseline } : undefined}
                format={formatUsd}
                legend={false}
              />
            </Section>
          ))}
        </Grid>
        <Section
          heading={moneyGroup === "Paper" ? "What $1,000 is now, paper" : "What $1,000 became, backtests"}
          caption="Ranked by official ending dollars, net of the cost labelled in the table. Buy-and-hold is in the table and as a dashed line on each chart, not as one blended bar, because the test windows differ."
        >
          <Bars bars={moneyGroup === "Paper" ? MONEY_BARS_PAPER : MONEY_BARS_BT} />
        </Section>
        {moneyGroup === "Backtests" && MONEY_GROSS.length > 0 ? (
          <Section
            heading="Net after Kraken costs vs gross"
            caption="Only tests whose holdout trade file can be compounded on a $1,000 stake at the Kraken-primary cost. Gross is the same fills with no fee, spread, or slippage."
          >
            <ColumnSeries
              labels={MONEY_GROSS.map((g) => g.name)}
              series={[
                { name: "Net $ (Kraken-primary)", values: MONEY_GROSS.map((g) => g.net) },
                { name: "Gross $", values: MONEY_GROSS.map((g) => g.gross) },
              ]}
              format={formatUsd}
            />
          </Section>
        ) : null}
        <Table
          columns={["Method", "Test", "Net $", "Gross $", "Hold $", "Trades", "Window", "Notes"]}
          align={["start", "start", "end", "end", "end", "end", "start", "start"]}
          rows={MONEY_ROWS.filter((r) => (moneyGroup === "Paper" ? r.source === "paper" : r.source === "backtest")).map((r) => [
            r.name + (r.smallSample ? " (small sample)" : ""),
            r.source === "paper" ? "Paper (live)" : "Backtest",
            r.endUsd === null ? "—" : formatUsd(r.endUsd),
            r.grossUsd === null ? "—" : formatUsd(r.grossUsd),
            r.bhUsd === null ? "—" : formatUsd(r.bhUsd),
            r.openTrades > 0 && (r.trades || 0) === 0
              ? `${r.openTrades} open`
              : `${r.trades === null ? "—" : String(r.trades)}${r.openTrades ? `, ${r.openTrades} open` : ""}`,
            r.window,
            [r.cost, r.kt1Usd !== null && r.kt1Usd !== undefined ? `Kraken T1 ending, no path: ${formatUsd(r.kt1Usd)}` : "", r.note].filter(Boolean).join(" "),
          ])}
        />
        <Section heading="No $ result yet" caption="Filters, research-only methods, and paper books that have not yet taken or marked a trade.">
          <Table
            columns={["Method", "Why"]}
            align={["start", "start"]}
            rows={MONEY_NONE.map((r) => [r.name, r.reason])}
          />
        </Section>
      </Section>

      <Section heading="Cost rule in force" id="cost">
        <Properties
          items={[
            { label: "Exchange trades", value: "Cost per round trip = the larger of (Kraken Pro fee 0.80% each way, so 1.60%, plus the live spread and slippage) and a 0.70% floor." },
            { label: "Extra hurdle", value: "A result must also hold up at twice that cost, which is at least 3.20% round-trip (2 x 1.60%)." },
            { label: "Spread measured", value: "__SPREAD__" },
            { label: "DEX trades", value: "__DEX__" },
            { label: "Sensitivity only", value: "Binance.US at 0.14% or 0.18%, Kraken maker fees, OKX US and Bitstamp are labelled sensitivity only and never decide pass or fail." },
            { label: "Source", value: "__SOURCE__" },
          ]}
        />
      </Section>

      <Section heading="Paper fleet" id="fleet" caption="Each method starts with a $1,000 paper bankroll. __FLEETSTAMP__">
        <Table
          columns={["Method", "Venue", "Status", "Open / closed", "Equity", "Return"]}
          align={["start", "start", "start", "end", "end", "end"]}
          rows={FLEET.map((r) => [
            r.name,
            r.segment,
            fleetPill(r.status),
            `${r.open} / ${r.closed}`,
            fmtUsd(r.equity),
            fmtSignedPct(r.ret),
          ])}
        />
        <Text>__FLEETTEXT__</Text>
        <Section heading="Closed trades">
          <Table
            columns={["Trade", "Size", "Gross", "Net", "Net at 2x", "Exit"]}
            align={["start", "end", "end", "end", "end", "start"]}
            rows={CLOSED_TRADES.map((t) => [
              t.label,
              fmtUsd(t.size, 0),
              fmtSignedUsd(t.gross),
              fmtSignedUsd(t.net),
              fmtSignedUsd(t.net2x),
              t.exit,
            ])}
          />
        </Section>
        <Section heading="Open trades">
          <Table
            columns={["Trade", "Size", "Gross now", "Net, Kraken rule", "Opened"]}
            align={["start", "end", "end", "end", "start"]}
            rows={OPEN_TRADES.map((t) => [
              t.label,
              fmtUsd(t.size, 0),
              fmtSignedUsd(t.gross),
              fmtSignedUsd(t.net),
              t.opened,
            ])}
          />
        </Section>
      </Section>

      <Section
        heading="Methods"
        id="methods"
        actions={
          <Segmented
            options={[
              { value: "All", label: "All", count: METHODS.length },
              { value: "Experimental", label: "Experimental", count: METHODS.filter((m) => m.category === "Experimental").length },
              { value: "Standard", label: "Standard", count: METHODS.filter((m) => m.category === "Standard").length },
            ]}
            value={category}
            onChange={setCategory}
          />
        }
      >
        <Segmented
          options={[
            { value: "Verdicts", label: "Verdicts" },
            { value: "Numbers", label: "Numbers" },
          ]}
          value={view}
          onChange={setView}
        />
        <Text>O1, O2 and O3 are the three Overseers. A filter skips bad trades; a signal says when to buy. Reject means do not use it, Shrink means use only as a veto or for context.</Text>
        {view === "Verdicts" ? (
          <Table
            columns={["Method", "Use", "O1", "O2", "O3", "Stage"]}
            align={["start", "start", "start", "start", "start", "start"]}
            rows={visible.map((m) => [m.name, m.use, pill(m.o1), pill(m.o2), pill(m.o3), m.stage])}
          />
        ) : (
          <Table
            columns={["Method", "What was measured"]}
            align={["start", "start"]}
            rows={visible.map((m) => [m.name, m.measured])}
          />
        )}
      </Section>

      <Section heading="Verdicts by family" id="family" caption="Counts of Overseer 1, 2 and 3 verdicts across the methods in each family.">
        <ColumnSeries labels={VERDICT_SERIES.labels} series={VERDICT_SERIES.series} stacked />
      </Section>

      <Section heading="Batch 07 results" id="b07">
        <Table
          columns={["Test", "Holdout n", "Gross, bps", "Net, Kraken cost", "Net, 0.70% floor"]}
          align={["start", "end", "end", "end", "end"]}
          rows={B07.map((r) => [
            r.name,
            r.n,
            r.gross,
            `${r.net_kraken} (t ${r.net_kraken_t})`,
            `${r.net70} (t ${r.net70_t})`,
          ])}
        />
        <Text>All 10 testable items failed. Net figures are basis points per trade, or per week where marked. The holdouts are used up, so none of these can be re-run on the same data.</Text>
      </Section>

      <Section heading="Veto and filter plans" id="vetoes">
        <Table
          columns={["Plan", "O1", "O2", "O3", "What it means"]}
          align={["start", "start", "start", "start", "start"]}
          rows={PREREGS.map((r) => [r.name, pill(r.o1), pill(r.o2), pill(r.o3), r.note])}
        />
      </Section>

      <Section heading="Backtest results" id="backtests">
        <Text>These ran before the Kraken rule, under the 0.70% cost floor or the test's own stated costs.</Text>
        <Section heading="Strategy tests">
          <Table
            columns={["Method", "Trades", "Return", "Buy-and-hold", "t", "Holdout"]}
            align={["start", "end", "end", "end", "end", "start"]}
            rows={strategyRows.map((b) => [
              b.method,
              fmtNum(b.trade_count, 0),
              fmtSignedPct(b.return),
              fmtSignedPct(b.baseline),
              b.t_stat === null ? "—" : b.t_stat.toFixed(2),
              holdoutPill(b.holdout_pass),
            ])}
          />
        </Section>
        <Section heading="Filter tests">
          <Table
            columns={["Method", "Precision", "Recall", "Good tokens flagged", "Holdout"]}
            align={["start", "end", "end", "end", "start"]}
            rows={filterRows.map((b) => [
              b.method,
              fmtPct(b.precision),
              fmtPct(b.recall),
              b.good_tokens_wrongly_flagged === null || b.total_good_tokens === null
                ? "—"
                : `${fmtNum(b.good_tokens_wrongly_flagged, 0)} of ${fmtNum(b.total_good_tokens, 0)}`,
              holdoutPill(b.holdout_pass),
            ])}
          />
        </Section>
        <Section
          heading="Equity vs. baseline"
          caption={chart.caption}
          actions={
            <Segmented
              options={CHARTS.map((c) => ({ value: c.id, label: c.option }))}
              value={chartId}
              onChange={setChartId}
            />
          }
        >
          <LineChart
            points={points}
            ceiling={chart.ceiling}
            floor={chart.floor}
            labels={[chart.lineLabel]}
            secondary={chart.hasBaseline ? { label: chart.secLabel, values: chart.baseline } : undefined}
            format={chart.kind === "usd" ? formatUsd : formatIndex}
          />
        </Section>
      </Section>

      <Section heading="Data logging and venues" id="venues">
        <Properties
          items={[
            { label: "Quote logger", value: "__LOGGER__" },
            { label: "Primary venue", value: "Kraken Pro" },
            { label: "Also logged", value: "Gemini, Bitstamp and OKX US top-of-book, for description only" },
            { label: "Skipped", value: "Crypto.com, because its terms forbid automated data collection" },
            {/* Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): visible label "Off-limits" (Deribit and data.binance.vision) is withdrawn as a desk verdict; facts: Deribit Terms of Service §2.4 and the Restricted Jurisdictions page (updated 2026-10-06) prohibit access or use by a person located, incorporated, otherwise established in, or a resident of the United States; data.binance.vision is covered by the team data rule that tradable tests use Coinbase, Kraken, or Binance.US prices only. Rendering left unchanged. */}
            { label: "Off-limits", value: "Deribit and data.binance.vision" },
          ]}
        />
      </Section>

      <Section heading="Next tests" id="next">
        <NumberedList items={NEXT_TESTS} />
      </Section>
    </Page>
  );
}
