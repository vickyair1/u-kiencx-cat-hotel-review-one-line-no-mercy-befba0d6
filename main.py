import os
from pathlib import Path

first = "The staff carried me to bed, then woke me for photos; the food is acceptable, "
second = "the service is not — I have left a hairball in the lobby."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(first + second, encoding="utf-8")
