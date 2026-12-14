# Tomato Leaf Disease Diagnosis — Antigravity Plugin

An Antigravity (`agy`) plugin that bundles the **Tomato Leaf Disease Diagnosis** remote MCP server (`io.github.sudhir2016/tomato-leaf-diagnosis`) together with a companion workflow skill for seamless local and remote image diagnosis.

## Included Customizations

- **[`plugin.json`](./plugin.json)** — Plugin manifest, icon reference ([`assets/logo.svg`](./assets/logo.svg)), and Marketplace metadata.
- **[`mcp_config.json`](./mcp_config.json)** — Connects Antigravity to `https://sudhir2016-mcp-test.hf.space/gradio_api/mcp/` over Streamable HTTP (uses the short server key `api` so the namespaced tool `mcp_tomato-leaf-diagnosis_api_mcp_test_diagnose_tomato_leaf` stays under the 64-character tool-name limit).
- **[`skills/tomato-leaf-diagnosis/SKILL.md`](./skills/tomato-leaf-diagnosis/SKILL.md)** — Progressive-disclosure skill that teaches the agent to upload local leaf photos via [`scripts/upload_image.py`](./skills/tomato-leaf-diagnosis/scripts/upload_image.py) before calling the Gradio MCP endpoint, and how to report predictions and combined blight probability.

## Quick Install

Install directly from GitHub using the Antigravity CLI:

```powershell
agy plugin install https://github.com/sudhir2016/tomato-leaf-diagnosis
```

Or validate and install from a local clone:

```powershell
# 1. Validate the plugin manifest and bundled files
agy plugin validate --strict ./tomato-leaf-diagnosis

# 2. Install globally into Antigravity
agy plugin install ./tomato-leaf-diagnosis

# 3. Verify installation
agy plugin list
```

## Workspace-Scoped Alternative

To scope this plugin to a single repository without installing globally, copy the `tomato-leaf-diagnosis` directory into `.agents/plugins/tomato-leaf-diagnosis` at the root of your repository.
