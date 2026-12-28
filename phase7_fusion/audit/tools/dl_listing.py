"""CP0+ D1: list a Google Drive folder with gdown (skip_download=True), write CSV (name,path,id)."""
import csv, sys
import gdown

url, out_csv, out_root = sys.argv[1], sys.argv[2], sys.argv[3]
files = gdown.download_folder(url, output=out_root, skip_download=True, quiet=False)
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "path", "local_path"])
    for x in files or []:
        w.writerow([x.id, x.path, x.local_path])
print("n_files", len(files or []))
