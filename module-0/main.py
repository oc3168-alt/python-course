from rich.console import Console
from rich.table import Table

table = Table(title="My stocks")
table.add_column("Ticker", style="cyan")
table.add_column("Price", style="green")
table.add_row("AAPL", "$190.00")
table.add_row("MSFT", "$410.50")
table.add_row("TSLA", "$250.20")

Console().print(table)

print("Pushed from my PC")
