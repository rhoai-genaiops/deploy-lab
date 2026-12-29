import sys, nbformat, time
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError
path = sys.argv[1]; timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 900
nb = nbformat.read(path, as_version=4)
client = NotebookClient(nb, timeout=timeout, kernel_name="python3", resources={"metadata": {"path": __import__("os").path.dirname(path) or "."}})
t = time.time()
try:
    client.execute()
    print(f"PASS {path} ({int(time.time()-t)}s)")
except CellExecutionError as e:
    idx = next((i for i, c in enumerate(nb.cells) if c.cell_type == "code" and any(o.get("output_type") == "error" for o in c.get("outputs", []))), None)
    src = nb.cells[idx].source[:300] if idx is not None else ""
    print(f"FAIL {path} at cell {idx} ({int(time.time()-t)}s)\n--- cell source ---\n{src}\n--- error ---\n{str(e)[-1200:]}")
finally:
    nbformat.write(nb, "/tmp/out-" + path.replace("/", "_"))
