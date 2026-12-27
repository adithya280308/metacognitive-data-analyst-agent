import os
import json
import urllib.request
import urllib.error
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()
METABASE_URL = "http://localhost:3000"

API_KEY = os.getenv("METABASE_API_KEY", "")

mcp = FastMCP("Metabase BI Server")


def mb_request(endpoint: str, method: str = "GET", payload: dict = None) -> dict:
    url = f"{METABASE_URL}{endpoint}"
    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode("utf-8") if payload else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Metabase API {e.code} on {method} {endpoint}: {error_body}")


@mcp.tool()
def list_metabase_databases() -> str:
    """List all connected databases in Metabase to find the database ID."""
    dbs = mb_request("/api/database")
    db_list = dbs.get("data", dbs) if isinstance(dbs, dict) else dbs
    return json.dumps([{"id": d["id"], "name": d["name"]} for d in db_list])


@mcp.tool()
def create_metabase_chart(
    name: str,
    database_id: int,
    sql_query: str,
    display_type: str = "bar",
    x_axis_column: str = "",
    y_axis_column: str = "",
) -> str:
    """Create and save a chart (card) in Metabase. display_type can be 'bar', 'line', 'area', 'pie', 'scalar', or 'table'."""
    viz_settings = {}
    if x_axis_column and y_axis_column:
        viz_settings = {
            "graph.dimensions": [x_axis_column],
            "graph.metrics": [y_axis_column],
        }

    payload = {
        "name": name,
        "type": "question",
        "display": display_type,
        "dataset_query": {
            "lib/type": "mbql/query",
            "database": int(database_id),
            "stages": [
                {
                    "lib/type": "mbql.stage/native",
                    "native": sql_query,
                }
            ],
        },
        "visualization_settings": viz_settings,
    }

    card = mb_request("/api/card", method="POST", payload=payload)
    return json.dumps({
        "card_id": card["id"],
        "url": f"{METABASE_URL}/question/{card['id']}",
    })


@mcp.tool()
def create_metabase_dashboard(title: str, description: str, card_ids: list[int]) -> str:
    """Create a Metabase dashboard and place saved chart card_ids onto it in a grid layout."""
    dash = mb_request(
        "/api/dashboard",
        method="POST",
        payload={"name": title, "description": description},
    )
    dash_id = dash["id"]

    dashcards = []
    for idx, cid in enumerate(card_ids):
        dashcards.append({
            "id": -(idx + 1),
            "card_id": int(cid),
            "row": (idx // 2) * 6,
            "col": (idx % 2) * 12,
            "size_x": 12,
            "size_y": 6,
        })

    mb_request(
        f"/api/dashboard/{dash_id}",
        method="PUT",
        payload={"dashcards": dashcards},
    )
    return f"Dashboard created! View it live at: {METABASE_URL}/dashboard/{dash_id}"


if __name__ == "__main__":
    mcp.run()
