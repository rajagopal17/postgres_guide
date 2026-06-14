from dotenv import load_dotenv
load_dotenv()

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich import box
from rich.text import Text

from src.db import list_databases
from src.browser import list_tables, list_columns, list_indexes, list_vector_columns
from src.query import run_sql
from src.semantic import semantic_search
from src.domain import get_domain_summary

console = Console()


# ── helpers ────────────────────────────────────────────────────────────────

def pick(options: list[str], prompt: str) -> str | None:
    if not options:
        console.print("[yellow]No items found.[/yellow]")
        return None
    for i, opt in enumerate(options, 1):
        console.print(f"  [cyan]{i}[/cyan]. {opt}")
    choice = Prompt.ask(prompt, default="0")
    if choice == "0":
        return None
    try:
        idx = int(choice) - 1
        return options[idx]
    except (ValueError, IndexError):
        console.print("[red]Invalid selection.[/red]")
        return None


def render_results(columns: list[str], rows: list[tuple], title: str = "Results") -> None:
    if not rows:
        console.print("[yellow]No rows returned.[/yellow]")
        return
    t = Table(title=title, box=box.SIMPLE_HEAVY, show_lines=True)
    for col in columns:
        t.add_column(str(col), overflow="fold", max_width=40)
    for row in rows:
        t.add_row(*[str(v) if v is not None else "[dim]NULL[/dim]" for v in row])
    console.print(t)


# ── flows ───────────────────────────────────────────────────────────────────

def flow_browse() -> None:
    console.rule("[bold blue]Browse Databases")
    dbs = list_databases()
    db = pick(dbs, "Select database (0 to cancel)")
    if not db:
        return

    tables = list_tables(db)
    if not tables:
        console.print(f"[yellow]No tables found in '{db}'.[/yellow]")
        return

    table = pick(tables, "Select table (0 to cancel)")
    if not table:
        return

    # Columns
    cols = list_columns(db, table)
    ct = Table(title=f"Columns — {db}.{table}", box=box.SIMPLE)
    ct.add_column("Column", style="cyan")
    ct.add_column("Type")
    ct.add_column("Nullable")
    for c in cols:
        ct.add_row(c["name"], c["type"], c["nullable"])
    console.print(ct)

    # Indexes
    idxs = list_indexes(db, table)
    if idxs:
        it = Table(title="Indexes", box=box.SIMPLE)
        it.add_column("Index Name", style="green")
        it.add_column("Unique")
        it.add_column("Primary")
        it.add_column("Columns")
        for ix in idxs:
            it.add_row(
                ix["name"],
                "✓" if ix["unique"] else "",
                "✓" if ix["primary"] else "",
                ", ".join(ix["columns"]),
            )
        console.print(it)

    # Domain summary option
    if Confirm.ask(f"\nGet AI domain summary for '{table}'?", default=False):
        with console.status("Asking OpenAI..."):
            summary = get_domain_summary(db, table)
        console.print(Panel(summary, title=f"Domain — {table}", border_style="magenta"))


def flow_query_sql() -> None:
    console.rule("[bold blue]Raw SQL Query")
    dbs = list_databases()
    db = pick(dbs, "Select database (0 to cancel)")
    if not db:
        return

    tables = list_tables(db)
    default_table = tables[0] if tables else "your_table"
    console.print(f"[dim]Tables: {', '.join(tables[:10])}{'...' if len(tables) > 10 else ''}[/dim]")

    sql = Prompt.ask(
        "SQL",
        default=f"SELECT * FROM {default_table} LIMIT 10",
    )
    try:
        with console.status("Running query..."):
            columns, rows = run_sql(db, sql)
        render_results(columns, rows, title=f"Query on {db}")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


def flow_semantic_search() -> None:
    console.rule("[bold blue]Semantic Search")
    dbs = list_databases()
    db = pick(dbs, "Select database (0 to cancel)")
    if not db:
        return

    tables = list_tables(db)
    table = pick(tables, "Select table (0 to cancel)")
    if not table:
        return

    vector_cols = list_vector_columns(db, table)
    if not vector_cols:
        console.print(f"[red]No vector columns found in '{table}'.[/red]")
        return

    if len(vector_cols) == 1:
        vcol = vector_cols[0]
        console.print(f"[green]Using vector column:[/green] {vcol}")
    else:
        vcol = pick(vector_cols, "Select vector column (0 to cancel)")
        if not vcol:
            return

    all_cols = list_columns(db, table)
    text_col = next(
        (c["name"] for c in all_cols if c["type"] in ("text", "character varying") and c["name"] != vcol),
        None,
    )

    query_text = Prompt.ask("Enter your search query")
    try:
        with console.status("Embedding and searching..."):
            columns, rows = semantic_search(db, table, vcol, query_text, top_k=7, text_col=text_col)
        render_results(columns, rows, title=f"Top 7 — {table}")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")


# ── main menu ───────────────────────────────────────────────────────────────

MENU = {
    "1": ("Browse databases / tables / indexes", flow_browse),
    "2": ("Run raw SQL query", flow_query_sql),
    "3": ("Semantic search (pgvector)", flow_semantic_search),
    "q": ("Quit", None),
}


def main() -> None:
    console.print(
        Panel.fit(
            Text("PostgreSQL Guide", style="bold white", justify="center"),
            subtitle="Docker · port 5434",
            border_style="blue",
        )
    )

    while True:
        console.print()
        for key, (label, _) in MENU.items():
            console.print(f"  [cyan]{key}[/cyan]  {label}")
        choice = Prompt.ask("\nChoice").strip().lower()

        if choice == "q":
            console.print("[dim]Bye.[/dim]")
            break
        elif choice in MENU:
            try:
                MENU[choice][1]()
            except KeyboardInterrupt:
                console.print("\n[dim]Cancelled.[/dim]")
        else:
            console.print("[red]Unknown option.[/red]")


if __name__ == "__main__":
    main()
