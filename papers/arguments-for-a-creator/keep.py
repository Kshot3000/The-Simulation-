"""Write one named line of data.js and leave the others alone."""
import json, pathlib
def save(name, value):
    f = pathlib.Path(__file__).with_name("data.js"); old = f.read_text().splitlines() if f.exists() else []
    f.write_text("\n".join([l for l in old if l and not l.startswith(f"window.{name}=")] + [f"window.{name}={json.dumps(value)};"]) + "\n")
