import json
from pathlib import Path

log_path = Path("/app/access.log")
output_path = Path("/app/output.json")

total_requests = 0
unique_clients = set()
page_counts = {}

with open(log_path) as f:
    for line in f:
        total_requests += 1
        parts = line.split()
        if len(parts) > 0:
            client = parts[0]
            unique_clients.add(client)
            for i, part in enumerate(parts):
                if part.startswith("GET") or part.startswith("POST"):
                    page = parts[i+1]
                    page_counts[page] = page_counts.get(page, 0) + 1
                    break

top_pages = sorted(page_counts.items(), key=lambda x: x[1], reverse=True)[:3]
top_pages_list = [{"page": p, "requests": c} for p, c in top_pages]

result = {
    "total_requests": total_requests,
    "unique_clients": len(unique_clients),
    "top_pages": top_pages_list
}

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(json.dumps(result, indent=2))