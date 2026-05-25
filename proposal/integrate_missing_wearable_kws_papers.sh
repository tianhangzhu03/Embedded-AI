#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
MISSING_DIR="$ROOT_DIR/papers/missing"
MANIFEST="$ROOT_DIR/wearable_kws_paper_manifest.tsv"
STATUS_FILE="$ROOT_DIR/papers/wearable_kws_download_status.tsv"
LOG_FILE="$ROOT_DIR/papers/wearable_kws_manual_integration_log.tsv"
TARGET_ROOT="$ROOT_DIR/papers/wearable_kws"

mkdir -p "$TARGET_ROOT"
printf "source_file\tmatched_filename\taction\tdestination\n" > "$LOG_FILE"

match_target() {
  local pdf="$1"
  local text
  text="$(pdftotext -f 1 -l 1 "$pdf" - 2>/dev/null | tr '\n' ' ')"

  case "$text" in
    *"STREAMING SMALL-FOOTPRINT KEYWORD SPOTTING USING SEQUENCE-TO-SEQUENCE MODELS"*)
      echo "04_streaming_small_footprint_seq2seq_2017.pdf" ;;
    *"Model Compression Applied to Small-Footprint Keyword Spotting"*)
      echo "36_model_compression_small_footprint_2016.pdf" ;;
    *"Broadcasted Residual Learning for Efficient Keyword Spotting"*)
      echo "07_broadcasted_residual_learning_2021.pdf" ;;
    *"A Novel Loss Function and Training Strategy for Noise-Robust Keyword Spotting"*)
      echo "12_noise_robust_loss_2021.pdf" ;;
    *"Keyword Spotting for Google Assistant Using Contextual Speech Recognition"*)
      echo "11_contextual_speech_recognition_2017.pdf" ;;
    *"HOTWORD CLEANER: DUAL-MICROPHONE ADAPTIVE NOISE CANCELLATION"*)
      echo "13_hotword_cleaner_2019.pdf" ;;
    *"A Real-World Dataset for Benchmarking False Alarm Rate in Keyword Spotting"*)
      echo "15_far_dataset_2023.pdf" ;;
    *"An Investigation Into On-device Personalization of End-to-end Automatic Speech Recognition Models"*)
      echo "32_on_device_personalization_e2e_asr_2019.pdf" ;;
    *"PERSONALIZED SPEECH RECOGNITION ON MOBILE DEVICES"*)
      echo "31_personalized_speech_recognition_mobile_2016.pdf" ;;
    *"Reduced Model Size Deep Convolutional Neural Networks for Small-Footprint Keyword Spotting"*)
      echo "45_reduced_model_size_dcnn_2021.pdf" ;;
    *"Towards On-device Domain Adaptation for Noise-Robust Keyword Spotting"*)
      echo "28_on_device_domain_adaptation_2022.pdf" ;;
    *"Convolutional Recurrent Neural Networks for Small-Footprint Keyword Spotting"*)
      echo "37_crnn_small_footprint_2017.pdf" ;;
    *)
      echo "" ;;
  esac
}

lookup_category() {
  local filename="$1"
  awk -F '\t' -v fn="$filename" 'NR>1 && $4==fn {print $2}' "$MANIFEST"
}

update_status() {
  local filename="$1"
  local new_status="$2"
  local new_note="$3"
  awk -F '\t' -v OFS='\t' -v fn="$filename" -v st="$new_status" -v note="$new_note" '
    NR==1 {print; next}
    $4==fn {$5=st; $6=note}
    {print}
  ' "$STATUS_FILE" > "$STATUS_FILE.tmp"
  mv "$STATUS_FILE.tmp" "$STATUS_FILE"
}

shopt -s nullglob
for pdf in "$MISSING_DIR"/*.pdf; do
  source_name="$(basename "$pdf")"
  matched_filename="$(match_target "$pdf")"

  if [[ -z "$matched_filename" ]]; then
    printf "%s\t%s\t%s\t%s\n" "$source_name" "" "unmatched" "$pdf" >> "$LOG_FILE"
    continue
  fi

  category="$(lookup_category "$matched_filename")"
  if [[ -z "$category" ]]; then
    printf "%s\t%s\t%s\t%s\n" "$source_name" "$matched_filename" "manifest_lookup_failed" "$pdf" >> "$LOG_FILE"
    continue
  fi

  dest_dir="$TARGET_ROOT/$category"
  mkdir -p "$dest_dir"
  canonical_dest="$dest_dir/$matched_filename"

  if [[ -f "$canonical_dest" ]]; then
    duplicate_dest="$dest_dir/manual_${source_name}"
    mv "$pdf" "$duplicate_dest"
    printf "%s\t%s\t%s\t%s\n" "$source_name" "$matched_filename" "duplicate_preserved" "$duplicate_dest" >> "$LOG_FILE"
  else
    mv "$pdf" "$canonical_dest"
    update_status "$matched_filename" "manually_added" "$canonical_dest"
    printf "%s\t%s\t%s\t%s\n" "$source_name" "$matched_filename" "manually_added" "$canonical_dest" >> "$LOG_FILE"
  fi
done

echo "Finished. See $LOG_FILE"
