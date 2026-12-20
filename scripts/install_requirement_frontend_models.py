"""Explicit setup only: install pinned local Stanza weights, never called at runtime."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
def digest(path):
    hasher=hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda:handle.read(1024*1024),b""):
            hasher.update(block)
    return hasher.hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir",type=Path,default=ROOT/"models/requirement_frontend")
    parser.add_argument("--from-local",type=Path,help="Copy verified files from this local model root; no network")
    args=parser.parse_args()
    manifest=json.loads((ROOT/"configs/requirement_frontend_models.json").read_text(encoding="utf-8"))
    args.model_dir.mkdir(parents=True,exist_ok=True)
    for item in manifest["files"]:
        relative=Path(item["path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("invalid_model_manifest_path")
        target=args.model_dir/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():
            if target.stat().st_size != item["bytes"] or digest(target) != item["sha256"]:
                raise ValueError(f"Existing model checksum mismatch: {target}")
        else:
            temporary=target.with_suffix(".part")
            if args.from_local:
                shutil.copyfile(args.from_local/relative,temporary)
            else:
                with urlopen(item["url"],timeout=60) as response,temporary.open("wb") as handle:
                    shutil.copyfileobj(response,handle)
            if temporary.stat().st_size != item["bytes"] or digest(temporary) != item["sha256"]:
                raise ValueError(f"Downloaded model checksum mismatch: {relative}")
            temporary.replace(target)
        print(f"Verified {relative}: {item['bytes']} bytes")
    # This registry excerpt comes from upstream's pinned release. It contains no
    # weights; runtime paths are all explicit and download_method=None.
    registry=ROOT/"configs/requirement_frontend_resources.json"
    shutil.copyfile(registry,args.model_dir/"resources.json")
    (args.model_dir/"installation.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
