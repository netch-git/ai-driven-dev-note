#!/usr/bin/env python3
"""Fetch live GitHub metadata for the curated 100 repos and tracked status repos.

Uses the authenticated `gh api graphql` CLI (never prints tokens).
Updates `resources/github-repos-100.csv` idempotently and saves a dated JSON
snapshot under `resources/snapshots/<YYYY-MM-DD>-github-metadata.json`.
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "resources" / "github-repos-100.csv"
SNAPSHOT_DIR = ROOT / "resources" / "snapshots"

TRACKED_STATUS_REPOS = [
    ("AutoGen", "microsoft/autogen", "archived_deprecated", "microsoft/agent-framework"),
    ("Continue", "continuedev/continue", "readme_unmaintained_readonly", ""),
    ("Roo Code", "RooCodeInc/Roo-Code", "archived_deprecated", ""),
    ("Void", "voideditor/void", "active_correction", ""),
    ("Void Legacy", "voideditor/void-legacy", "legacy_backup", "voideditor/void"),
    ("Refact.ai", "smallcloudai/refact", "archived_deprecated", ""),
    ("openai/skills", "openai/skills", "readme_deprecated", "openai/plugins"),
    ("openai/plugins", "openai/plugins", "successor", ""),
    ("GSD Core", "open-gsd/gsd-core", "successor", ""),
]

# Verified manual notes for repositories where GitHub SPDX detection returns
# NOASSERTION or None (based on direct LICENSE / root directory inspection).
CUSTOM_LICENSE_NOTES: dict[str, str] = {
    "abhigyanpatwari/GitNexus": "PolyForm-NC-1.0（非商用限定）",
    "hesreallyhim/awesome-claude-code": "CC-BY-NC-ND-4.0（非商用・改変禁止）",
    "e2b-dev/awesome-ai-agents": "CC-BY-NC-SA-4.0（非商用・継承）",
    "oraios/serena": "MIT (SolidLSP) / GPL-3.0-or-later (本体)",
    "open-webui/open-webui": "Open WebUI License（独自制限あり）",
    "langgenius/dify": "Modified Apache-2.0（追加条件あり）",
    "n8n-io/n8n": "Fair-code / Sustainable Use License（main以外非許諾注記）",
    "weaviate/weaviate": "BSD-3-Clause / Weaviate License混在",
    "mastra-ai/mastra": "Apache-2.0 + ee/配下別ライセンス",
    "langfuse/langfuse": "MIT + ee/・web/src/ee/等商用ライセンス",
    "BerriAI/litellm": "MIT + litellm/enterprise/商用ライセンス",
    "TabbyML/tabby": "Apache-2.0 + ee/配下別ライセンス",
    "FlowiseAI/Flowise": "Apache-2.0 + 一部商用ライセンス混在",
    "f/prompts.chat": "デュアルライセンス（コード部/コンテンツ部別規約）",
    "modelcontextprotocol/servers": "MIT→Apache-2.0移行中",
    "irresi/awesome-agentic-knowledge-base": "MIT（LICENSE本文確認済）",
    "anthropics/skills": "ルートLICENSE未配置",
    "agno-agi/agno-skills": "ルートLICENSE未配置",
    "proflead/codex-skills-library": "ルートLICENSE未配置",
    "Prat011/awesome-llm-skills": "ルートLICENSE未配置",
    "dyronrh/awesome-agentops-landscape": "ルートLICENSE未配置",
    "subinium/awesome-claude-code": "ルートLICENSE未配置",
}

CSV_FIELDNAMES = [
    "no",
    "category_no",
    "category_name",
    "listed_repo",
    "canonical_repo",
    "renamed",
    "url",
    "stars",
    "forks",
    "primary_language",
    "spdx_license",
    "license_note",
    "is_archived",
    "archived_at",
    "pushed_at",
    "latest_release_tag",
    "latest_release_date",
    "verified_at",
    "summary",
]


def fetch_graphql_batch(repo_list: list[str]) -> tuple[dict, list]:
    parts = []
    for idx, full in enumerate(repo_list):
        owner, name = full.split("/", 1)
        parts.append(
            f'r{idx}: repository(owner: "{owner}", name: "{name}") {{ '
            "nameWithOwner url description stargazerCount forkCount "
            "isArchived archivedAt pushedAt updatedAt "
            "primaryLanguage { name } "
            "licenseInfo { spdxId name } "
            "latestRelease { tagName publishedAt } "
            "}"
        )
    query = "query { " + " ".join(parts) + " }"
    proc = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"gh api graphql failed (code {proc.returncode}): {proc.stderr.strip()}"
        )
    payload = json.loads(proc.stdout) if proc.stdout.strip() else {}
    return payload.get("data") or {}, payload.get("errors") or []


def resolve_license_note(canonical_repo: str, listed_repo: str, spdx: str) -> str:
    if spdx and spdx != "NOASSERTION":
        return ""
    if canonical_repo in CUSTOM_LICENSE_NOTES:
        return CUSTOM_LICENSE_NOTES[canonical_repo]
    if listed_repo in CUSTOM_LICENSE_NOTES:
        return CUSTOM_LICENSE_NOTES[listed_repo]
    if spdx == "NOASSERTION":
        return "要個別LICENSE確認（NOASSERTION）"
    return "ルートLICENSE未配置または未検出"


def iso_date(value: str | None) -> str:
    if not value:
        return ""
    return value.split("T", 1)[0]


def main() -> int:
    if not CSV_PATH.exists():
        print(f"ERROR: CSV not found: {CSV_PATH}", file=sys.stderr)
        return 1

    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        input_rows = list(csv.DictReader(f))

    if len(input_rows) != 100:
        print(f"ERROR: Expected 100 rows in CSV, got {len(input_rows)}", file=sys.stderr)
        return 1

    now_utc = datetime.now(timezone.utc)
    verified_at = now_utc.strftime("%Y-%m-%d")
    fetched_timestamp = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")

    # Fetch the 100 curated repos in batches of 25.
    repo_results: list[tuple[dict, dict | None]] = []
    graphql_errors: list = []
    batch_size = 25
    for start in range(0, len(input_rows), batch_size):
        batch = input_rows[start : start + batch_size]
        listed_names = [
            (r.get("listed_repo") or r.get("repo") or "").strip() for r in batch
        ]
        data, errs = fetch_graphql_batch(listed_names)
        graphql_errors.extend(errs)
        for j, row in enumerate(batch):
            repo_results.append((row, data.get(f"r{j}")))

    # Fetch tracked deprecated / successor repos.
    tracked_names = [item[1] for item in TRACKED_STATUS_REPOS]
    tracked_data, tracked_errs = fetch_graphql_batch(tracked_names)
    graphql_errors.extend(tracked_errs)

    missing = []
    updated_rows: list[dict] = []
    snapshot_repos: list[dict] = []

    for row, info in repo_results:
        no = int(row["no"])
        cat_no = int(row["category_no"])
        cat_name = row["category_name"].strip()
        listed_repo = (row.get("listed_repo") or row.get("repo") or "").strip()
        summary = row["summary"].strip()

        if info is None:
            missing.append((no, listed_repo))
            continue

        canonical_repo = info["nameWithOwner"]
        renamed = canonical_repo.lower() != listed_repo.lower()
        lic_info = info.get("licenseInfo") or {}
        spdx = lic_info.get("spdxId") or ""
        license_note = resolve_license_note(canonical_repo, listed_repo, spdx)
        primary_lang = (info.get("primaryLanguage") or {}).get("name") or ""
        latest_rel = info.get("latestRelease") or {}
        latest_tag = latest_rel.get("tagName") or ""
        latest_date = iso_date(latest_rel.get("publishedAt"))
        is_archived = bool(info.get("isArchived"))
        archived_at = iso_date(info.get("archivedAt"))
        pushed_at = iso_date(info.get("pushedAt"))
        url = info.get("url") or f"https://github.com/{canonical_repo}"

        updated_rows.append(
            {
                "no": no,
                "category_no": cat_no,
                "category_name": cat_name,
                "listed_repo": listed_repo,
                "canonical_repo": canonical_repo,
                "renamed": "true" if renamed else "false",
                "url": url,
                "stars": int(info.get("stargazerCount") or 0),
                "forks": int(info.get("forkCount") or 0),
                "primary_language": primary_lang,
                "spdx_license": spdx,
                "license_note": license_note,
                "is_archived": "true" if is_archived else "false",
                "archived_at": archived_at,
                "pushed_at": pushed_at,
                "latest_release_tag": latest_tag,
                "latest_release_date": latest_date,
                "verified_at": verified_at,
                "summary": summary,
            }
        )

        snapshot_repos.append(
            {
                "no": no,
                "category_no": cat_no,
                "category_name": cat_name,
                "listed_repo": listed_repo,
                "canonical_repo": canonical_repo,
                "renamed": renamed,
                "license_note": license_note,
                "github": info,
            }
        )

    if missing:
        print(f"ERROR: Missing/404 repos: {missing}", file=sys.stderr)
        return 1

    # Strict validation assertions.
    assert len(updated_rows) == 100, f"Expected 100 updated rows, got {len(updated_rows)}"
    assert [r["no"] for r in updated_rows] == list(range(1, 101)), "Non-contiguous numbering"
    assert len({r["category_no"] for r in updated_rows}) == 12, "Expected 12 categories"
    assert all(r["stars"] >= 0 for r in updated_rows), "Invalid stars value"

    tracked_snapshot: list[dict] = []
    for idx, (label, repo_name, status_kind, successor) in enumerate(TRACKED_STATUS_REPOS):
        info = tracked_data.get(f"r{idx}")
        if info is None:
            print(f"WARNING: Tracked status repo missing: {repo_name}", file=sys.stderr)
        tracked_snapshot.append(
            {
                "label": label,
                "listed_repo": repo_name,
                "status_kind": status_kind,
                "successor": successor,
                "github": info,
            }
        )

    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
    snapshot_path = SNAPSHOT_DIR / f"{verified_at}-github-metadata.json"
    snapshot_payload = {
        "verified_at": verified_at,
        "fetched_at_utc": fetched_timestamp,
        "repo_count": len(snapshot_repos),
        "tracked_status_count": len(tracked_snapshot),
        "archived_in_100": [
            {
                "no": r["no"],
                "listed_repo": r["listed_repo"],
                "canonical_repo": r["canonical_repo"],
                "archived_at": r["archived_at"],
                "stars": r["stars"],
            }
            for r in updated_rows
            if r["is_archived"] == "true"
        ],
        "renamed_in_100": [
            {
                "no": r["no"],
                "listed_repo": r["listed_repo"],
                "canonical_repo": r["canonical_repo"],
            }
            for r in updated_rows
            if r["renamed"] == "true"
        ],
        "graphql_errors": graphql_errors,
        "repos": snapshot_repos,
        "tracked_status_repos": tracked_snapshot,
    }
    snapshot_path.write_text(
        json.dumps(snapshot_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDNAMES)
        writer.writeheader()
        writer.writerows(updated_rows)

    print(
        f"OK: verified {len(updated_rows)}/100 repos and {len(tracked_snapshot)} tracked status repos "
        f"(archived={len(snapshot_payload['archived_in_100'])}, "
        f"renamed={len(snapshot_payload['renamed_in_100'])}, "
        f"graphql_errors={len(graphql_errors)})"
    )
    print(f"Snapshot: {snapshot_path.relative_to(ROOT)}")
    print(f"CSV updated: {CSV_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
