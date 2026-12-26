import asyncio
from fastmcp import Client
from main import mcp

# (date, amount in INR, category, note)
DEMO = [
    ("2026-12-02", 250, "food", "lunch"),
    ("2026-12-05", 1200, "groceries", "weekly shopping"),
    ("2026-12-08", 180, "transport", "auto fare"),
    ("2026-12-12", 799, "bills", "mobile recharge"),
    ("2026-12-15", 450, "entertainment", "movie ticket"),
    ("2026-12-19", 1500, "health", "medicines"),
    ("2026-12-22", 2200, "shopping", "clothes"),
    ("2026-12-25", 600, "food", "dinner with friends"),
]


async def main():
    async with Client(mcp) as client:
        for date, amount, category, note in DEMO:
            await client.call_tool(
                "add_expense",
                {"date": date, "amount": amount, "category": category, "note": note},
            )
        result = await client.call_tool(
            "summarize", {"start_date": "2026-12-01", "end_date": "2026-12-31"}
        )
        print(result.data)


asyncio.run(main())
