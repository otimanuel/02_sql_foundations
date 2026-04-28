# Local Prototype Foundations

## Overview
This repository contains a Python-based local prototype for a decision system that processes structured asset records and produces action-oriented outputs.

The current prototype demonstrates validation, normalization, transformation, simple scoring, layered outputs, and a UI-facing payload structure.

## What this repository demonstrates
- Python-based record processing
- validation and normalization logic
- derived hint generation
- pressure/value/trust-oriented output structure
- batch processing of multiple records
- layered outputs for summary, comparison, ranked action, and detail
- lightweight test coverage
- logic-to-interface payload thinking

## Project Structure
```text
src/
  transformer.py

data/
  sample_input.json
  sample_input_2.json
  batch_input.json

output/
  sample_output.json
  sample_output_2.json
  batch_output.json
  summary_output.json
  comparison_output.json
  action_summary.json
  demo_view.json
  ui_payload.json
  demo_state.json
  screen_contract.json
  demo_flow.json

tests/
  test_transformer.py

notes/
  prototype_behavior_notes.md
  improved_scoring_notes.md
  two_record_behavior_notes.md
  batch_behavior_notes.md
  summary_output_notes.md
  comparison_output_notes.md
  demo_view_notes.md
  action_summary_notes.md
  ui_ready_payload_notes.md
  demo_state_notes.md
  screen_contract_notes.md
  demo_flow_notes.md
  usable_demo_script.md
  final_demo_explanation.md
  recruiter_facing_prototype_note.md
  employer_facing_prototype_summary.md
  final_prototype_pitch.md

README.md