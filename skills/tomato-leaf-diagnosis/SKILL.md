---
name: tomato-leaf-diagnosis
description: >-
  Diagnose tomato leaf images as healthy or one of 7 tomato plant diseases and
  assess combined blight risk using the Tomato Leaf Disease Diagnosis MCP tool.
  Use whenever the user provides a tomato leaf photo (local file path or HTTP/HTTPS URL)
  or asks to classify tomato plant leaf health, leaf spots, mold, or blight risk.
---

# Tomato Leaf Disease Diagnosis Workflow

This plugin exposes the `mcp_test_diagnose_tomato_leaf` tool via the `api` Streamable HTTP MCP server (`tomato-leaf-diagnosis_api`, endpoint `https://sudhir2016-mcp-test.hf.space/gradio_api/mcp/`).

> [!IMPORTANT]
> The MCP tool's `image` argument requires an **HTTP or HTTPS URL** (`Gradio File Input`), not a local filesystem path. Always upload local image files first before calling the MCP tool.

## Step 1: Prepare the Image URL

- **If the user provided an `http://` or `https://` URL:**
  Use that URL directly as the `image` parameter.

- **If the user provided a local image file (e.g., `.jpg`, `.jpeg`, `.png`, `.webp`):**
  1. Upload the file to the Gradio upload endpoint using the bundled zero-dependency helper script [upload_image.py](./scripts/upload_image.py):
     ```bash
     python "<path-to-this-skill>/scripts/upload_image.py" "<local-image-path>"
     ```
     *(Fallback using `curl` if Python is unavailable:)*
     ```bash
     curl.exe -sS -X POST "https://sudhir2016-mcp-test.hf.space/gradio_api/upload" -F "files=@<local-image-path>"
     ```
     Then prepend `https://sudhir2016-mcp-test.hf.space/gradio_api/file=` to the first path string returned in the JSON array.
  2. Note that uploading requires network access; if running inside a network-restricted sandbox, run only the upload command outside the sandbox.

## Step 2: Run the MCP Diagnosis Tool

1. Inspect the MCP tool schema for `mcp_test_diagnose_tomato_leaf` under the `tomato-leaf-diagnosis_api` (or `api`) MCP server if lazy-loaded.
2. Invoke `mcp_test_diagnose_tomato_leaf` with:
   ```json
   {
     "image": "<http-or-gradio-file-url>"
   }
   ```

## Step 3: Present the Results Clearly

Summarize the returned JSON dictionary for the user:
- **Top Prediction & Status**: Report `top_prediction` and `status`, along with `confidence` formatted as a percentage.
- **Blight Risk**: Highlight `combined_blight_probability` so growers can immediately spot early/late blight risk even when confidence is split across classes.
- **Differential Breakdown**: List the ranked candidates in `top_4_classes` when helpful for ambiguous or low-confidence predictions.
