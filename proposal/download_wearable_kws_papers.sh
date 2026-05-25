#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
MANIFEST="$ROOT_DIR/wearable_kws_paper_manifest.tsv"
OUT_DIR="$ROOT_DIR/papers/wearable_kws"
STATUS_FILE="$ROOT_DIR/papers/wearable_kws_download_status.tsv"

mkdir -p "$OUT_DIR"
printf "id\tcategory\ttier\tfilename\tstatus\tpath_or_note\n" > "$STATUS_FILE"

tail -n +2 "$MANIFEST" | while IFS=$'\t' read -r id category tier filename title source_url pdf_url; do
  category_dir="$OUT_DIR/$category"
  target_path="$category_dir/$filename"
  mkdir -p "$category_dir"

  if [[ "$pdf_url" == "NA" ]]; then
    printf "%s\t%s\t%s\t%s\tmissing_pdf_url\t%s\n" "$id" "$category" "$tier" "$filename" "$source_url" >> "$STATUS_FILE"
    continue
  fi

  if curl -L --fail --silent --show-error "$pdf_url" -o "$target_path"; then
    if [[ -s "$target_path" ]]; then
      printf "%s\t%s\t%s\t%s\tdownloaded\t%s\n" "$id" "$category" "$tier" "$filename" "$target_path" >> "$STATUS_FILE"
    else
      rm -f "$target_path"
      printf "%s\t%s\t%s\t%s\tempty_file\t%s\n" "$id" "$category" "$tier" "$filename" "$pdf_url" >> "$STATUS_FILE"
    fi
  else
    rm -f "$target_path"
    printf "%s\t%s\t%s\t%s\tdownload_failed\t%s\n" "$id" "$category" "$tier" "$filename" "$pdf_url" >> "$STATUS_FILE"
  fi
done

echo "Finished. See $STATUS_FILE"
