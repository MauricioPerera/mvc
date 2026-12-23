#!/usr/bin/env python3
"""Deterministic validator for Minimum Viable Context (MVC / CMV) v2.0 nodes.

Zero LLMs, zero network, zero subprocesses. Python 3.10+ stdlib only.
Compatible with the minimal YAML frontmatter dialect used by KDD's
scripts/validate_okf.py.

Usage:
    python scripts/validate_mvc.py <file_or_dir> [options]

Options:
    --max-words N          Max body word count before WARNING [LENGTH] (default: 800)
    --allow-placeholders   Allow <placeholder> tokens (useful for templates)
    --strict               Exit 1 on warnings as well as errors
    --knowledge-dir DIR    Explicit OKF root directory for LINK / ORPHAN checks
    --contracts-dir DIR    KDD contracts dir; blocks non-draft contracts if DENIED
    --json                 Emit JSON report

Exit codes:
    0  Validation passed (no errors; and no warnings under --strict)
    1  Validation failed (errors present, or warnings under --strict)
    2  Argument or I/O error
"""

from __future__ import annotations

import argparse
from datetime import date
import json
import os
import re
import sys
from typing import Any


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

VALID_STATUSES_DENIED = {"DENIED", "DENEGADO"}
VALID_STATUSES_CONDITIONAL = {"CONDITIONALLY_APPROVED", "APROBADO_CONDICIONAL"}
VALID_STATUSES_APPROVED = {"APPROVED", "APROBADO"}
STATUS_EQUIVALENTS = {
    status: group
    for group in (VALID_STATUSES_DENIED, VALID_STATUSES_CONDITIONAL, VALID_STATUSES_APPROVED)
    for status in group
}

ALL_VALID_STATUSES = set(STATUS_EQUIVALENTS)
VALID_OUTCOME_MODES = {"quant", "binary"}
VALID_PRD_READY = {"true", "false", "conditional"}
REQUIRED_OKF_KEYS = ("type", "title", "description", "tags")
MVC_TAGS = {"mvc", "cmv"}
INDEX_NAME = "index.md"
REQUIRED_SECTIONS = tuple(range(7))  # ## 0. through ## 6.

_ALLOWED_HTML_TAGS = {
    "a", "b", "br", "code", "details", "div", "em", "h1", "h2", "h3", "h4",
    "hr", "i", "img", "kbd", "li", "mark", "ol", "p", "pre", "small", "span",
    "strong", "sub", "summary", "sup", "table", "tbody", "td", "th", "thead",
    "tr", "ul",
}

_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)\n]*)\)")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_MULTILINE_LIST_RE = re.compile(r"^\s*-\s+\S")
_PLACEHOLDER_RE = re.compile(r"<([A-Za-zÀ-ÿ][^<>\n]{0,80})>")


# ---------------------------------------------------------------------------
# Findings helper
# ---------------------------------------------------------------------------

def _finding(file_label: str, rule: str, msg: str, level: str = "ERROR") -> dict[str, str]:
    return {"file": file_label, "level": level, "rule": rule, "msg": msg}


# ---------------------------------------------------------------------------
# Minimal YAML frontmatter parser (mirrors KDD scripts/validate_okf.py)
# ---------------------------------------------------------------------------

def _strip_yaml_comment(value: str) -> str:
    """Recognize comments after scalars and lists, preserving quoted hashes."""
    quote = None
    escaped = False
    for i, ch in enumerate(value):
        if escaped:
            escaped = False
        elif quote:
            if ch == "\\" and quote == '"':
                escaped = True
            elif quote == "'" and value.startswith("''", i):
                escaped = True
            elif ch == quote:
                quote = None
        elif ch in ("'", '"') and (i == 0 or value[i - 1] in "[, "):
            quote = ch
        elif ch == "#" and (i == 0 or value[i - 1].isspace()):
            return value[:i].rstrip()
    return value


def _split_inline_list(inner: str) -> list[str]:
    items: list[str] = []
    buf: list[str] = []
    quote: str | None = None
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
            buf.append(ch)
        elif ch == ",":
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    last = "".join(buf).strip()
    if last:
        items.append(last)
    return items


def _parse_scalar(value: str) -> Any:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(item) for item in _split_inline_list(inner)]
    if len(value) >= 2 and value[0] in ("'", '"') and value[-1] == value[0]:
        inner = value[1:-1]
        return inner.replace("''", "'") if value[0] == "'" else inner.replace('\\"', '"')
    return value


def _child_indent(lines: list[str], start: int, indent: int) -> int | None:
    for line in lines[start:]:
        if not line.strip():
            continue
        child_indent = len(line) - len(line.lstrip(" "))
        return child_indent if child_indent > indent else None
    return None


def _parse_block(lines: list[str], start: int, indent: int) -> tuple[dict[str, Any], int]:
    result: dict[str, Any] = {}
    i = start
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        cur_indent = len(line) - len(line.lstrip(" "))
        if cur_indent < indent:
            break
        if cur_indent > indent:
            i += 1
            continue
        stripped = line.strip()
        if ":" not in stripped:
            i += 1
            continue
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = _strip_yaml_comment(value.strip())
        if value == "":
            child_indent = _child_indent(lines, i + 1, indent)
            if child_indent is not None:
                child, j = _parse_block(lines, i + 1, child_indent)
                result[key] = child
                i = j
            else:
                result[key] = ""
                i += 1
        else:
            result[key] = _parse_scalar(value)
            i += 1
    return result, i


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, list[str]]:
    """Return (data_dict_or_none, body_str, raw_frontmatter_lines)."""
    lines = text.splitlines()
    if not lines:
        return None, text, []
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx >= len(lines) or lines[idx].strip() != "---":
        return None, text, []
    end: int | None = None
    for k in range(idx + 1, len(lines)):
        if lines[k].strip() == "---":
            end = k
            break
    if end is None:
        return None, text, []
    fm_lines = lines[idx + 1:end]
    body_lines = lines[end + 1:]
    data, _ = _parse_block(fm_lines, 0, 0)
    return data, "\n".join(body_lines), fm_lines


# ---------------------------------------------------------------------------
# Markdown helpers
# ---------------------------------------------------------------------------

def _strip_fenced_code(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def _strip_all_code(text: str) -> str:
    no_fences = _strip_fenced_code(text)
    return _INLINE_CODE_RE.sub("", no_fences)


def _extract_links(text: str) -> list[str]:
    clean = _strip_all_code(text)
    return [m.group(2) for m in _LINK_RE.finditer(clean)]


def _is_external(target: str) -> bool:
    t = target.strip()
    if t.startswith("#") or t.lower().startswith("mailto:"):
        return True
    return bool(_SCHEME_RE.match(t))


def _resolve_link(src_abs: str, target: str, kb_abs: str) -> tuple[str | None, bool]:
    if _is_external(target):
        return None, False
    t = target.strip().split("#", 1)[0].strip()
    t = t.split()[0] if t else ""
    if not t or t.startswith("/"):
        return None, False
    resolved = os.path.normpath(os.path.join(os.path.dirname(src_abs), t))
    try:
        inside = os.path.commonpath([resolved, kb_abs]) == kb_abs
    except ValueError:
        return resolved, False
    return resolved, inside


def _find_knowledge_root(src_abs: str, explicit_kb: str | None) -> str | None:
    if explicit_kb:
        return os.path.abspath(explicit_kb)
    cur = os.path.dirname(os.path.abspath(src_abs))
    while True:
        if os.path.basename(cur).lower() == "knowledge":
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            return None
        cur = parent


# ---------------------------------------------------------------------------
# Individual rule checks
# ---------------------------------------------------------------------------

def _validate_okf_frontmatter(file_label: str, data: dict[str, Any], fm_lines: list[str]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []

    for line in fm_lines:
        if _MULTILINE_LIST_RE.match(line):
            findings.append(_finding(
                file_label,
                "FM_SYNTAX",
                f"multiline YAML list not supported by KDD stdlib parser (use inline [...]): {line.strip()!r}",
            ))

    for key in REQUIRED_OKF_KEYS:
        if key not in data or data[key] == "" or data[key] is None:
            findings.append(_finding(file_label, "FM_KEY", f"missing or empty required OKF key: {key}"))

    if data.get("type") != "Concept":
        findings.append(_finding(
            file_label,
            "TYPE",
            f"type must be exactly 'Concept' for KDD/OKF compatibility (found: {data.get('type')!r})",
        ))

    tags = data.get("tags")
    if isinstance(tags, list):
        if len(tags) == 0:
            findings.append(_finding(file_label, "TAGS", "tags must be a non-empty inline list"))
        else:
            lower_tags: set[str] = set()
            for tag in tags:
                if not isinstance(tag, str) or not tag:
                    findings.append(_finding(file_label, "TAGS", f"invalid tag entry: {tag!r}"))
                elif tag != tag.lower():
                    findings.append(_finding(file_label, "TAGS", f"tag must be lowercase: {tag!r}"))
                else:
                    lower_tags.add(tag)
            if not (lower_tags & MVC_TAGS):
                findings.append(_finding(
                    file_label,
                    "TAGS",
                    "tags must include 'mvc' or 'cmv'",
                ))
    elif "tags" in data and data.get("tags") not in ("", None):
        findings.append(_finding(file_label, "TAGS", f"tags must be an inline list (found: {tags!r})"))

    return findings


def _pick_key(data: dict[str, Any], *names: str) -> tuple[str | None, Any]:
    for name in names:
        if name in data and data[name] not in ("", None):
            return name, data[name]
    return None, None


def _validate_mvc_frontmatter(
    file_label: str,
    data: dict[str, Any],
    *,
    allow_placeholders: bool = False,
) -> tuple[list[dict[str, str]], str | None]:
    findings: list[dict[str, str]] = []

    _, version = _pick_key(data, "mvc_version", "cmv_version")
    if version != "2.0":
        findings.append(_finding(
            file_label,
            "VERSION",
            f"mvc_version or cmv_version must be '2.0' (found: {version!r})",
        ))

    status_key, status = _pick_key(data, "mvc_status", "cmv_status")
    status_str = str(status) if status is not None else None
    if status_str not in ALL_VALID_STATUSES:
        findings.append(_finding(
            file_label,
            "STATUS",
            f"mvc_status/cmv_status must be one of {sorted(ALL_VALID_STATUSES)} (found: {status!r})",
        ))
        status_str = None

    if status_str and "mvc_status" in data and "cmv_status" in data:
        equivalents = STATUS_EQUIVALENTS[status_str]
        if any(str(data[key]) not in equivalents for key in ("mvc_status", "cmv_status")):
            findings.append(_finding(file_label, "GATE_CONSISTENCY", "mvc_status and cmv_status disagree"))

    _, owner = _pick_key(data, "owner", "decisor")
    if not isinstance(owner, str) or not owner.strip():
        findings.append(_finding(file_label, "OWNER", "missing or empty required key: owner (or decisor)"))

    updated = data.get("updated")
    is_date_placeholder = (
        allow_placeholders
        and isinstance(updated, str)
        and bool(_PLACEHOLDER_RE.fullmatch(updated.strip()))
    )
    if not is_date_placeholder:
        if not isinstance(updated, str) or not _DATE_RE.match(updated):
            findings.append(_finding(
                file_label,
                "DATE",
                f"updated must be YYYY-MM-DD (found: {updated!r})",
            ))
        else:
            try:
                date.fromisoformat(updated)
            except ValueError:
                findings.append(_finding(file_label, "DATE", f"updated is not a valid calendar date: {updated!r}"))

    gate = data.get("gate")
    if not isinstance(gate, dict):
        findings.append(_finding(file_label, "GATE", "missing or invalid 'gate' mapping in frontmatter"))
        return findings, status_str

    outcome_mode = gate.get("outcome_mode")
    if not isinstance(outcome_mode, str) or outcome_mode not in VALID_OUTCOME_MODES:
        findings.append(_finding(
            file_label,
            "GATE",
            f"gate.outcome_mode must be 'quant' or 'binary' (found: {outcome_mode!r})",
        ))

    prd_ready = str(gate.get("prd_ready", "")) if gate.get("prd_ready") is not None else ""
    if prd_ready not in VALID_PRD_READY:
        findings.append(_finding(
            file_label,
            "GATE",
            f"gate.prd_ready must be 'true', 'false', or 'conditional' (found: {gate.get('prd_ready')!r})",
        ))

    frozen_zones = gate.get("frozen_zones")
    if not isinstance(frozen_zones, list):
        findings.append(_finding(
            file_label,
            "GATE",
            f"gate.frozen_zones must be an inline list (found: {frozen_zones!r})",
        ))
        frozen_zones = None
    elif any(not isinstance(zone, str) or not zone.strip() for zone in frozen_zones):
        findings.append(_finding(file_label, "GATE", "each frozen zone must be a non-empty string"))

    if status_str and prd_ready in VALID_PRD_READY and frozen_zones is not None:
        if status_str in VALID_STATUSES_DENIED and prd_ready != "false":
            findings.append(_finding(
                file_label,
                "GATE_CONSISTENCY",
                f"{status_key}={status_str} requires gate.prd_ready='false' (found: {prd_ready!r})",
            ))
        elif status_str in VALID_STATUSES_CONDITIONAL:
            if prd_ready != "conditional":
                findings.append(_finding(
                    file_label,
                    "GATE_CONSISTENCY",
                    f"{status_key}={status_str} requires gate.prd_ready='conditional' (found: {prd_ready!r})",
                ))
            if len(frozen_zones) == 0:
                findings.append(_finding(
                    file_label,
                    "GATE_CONSISTENCY",
                    f"{status_key}={status_str} requires at least one entry in gate.frozen_zones",
                ))
        elif status_str in VALID_STATUSES_APPROVED:
            if prd_ready != "true":
                findings.append(_finding(
                    file_label,
                    "GATE_CONSISTENCY",
                    f"{status_key}={status_str} requires gate.prd_ready='true' (found: {prd_ready!r})",
                ))
            if len(frozen_zones) > 0:
                findings.append(_finding(
                    file_label,
                    "GATE_CONSISTENCY",
                    f"{status_key}={status_str} requires gate.frozen_zones=[] (found: {frozen_zones!r})",
                ))

    return findings, status_str


def _is_placeholder_match(inner: str) -> bool:
    stripped = inner.strip()
    if stripped.lower().startswith(("http://", "https://", "mailto:")):
        return False
    tag_name = stripped.lstrip("/").split()[0].rstrip("/").lower()
    if tag_name in _ALLOWED_HTML_TAGS:
        return False
    return True


def _iter_frontmatter_strings(obj: Any) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            out.extend(_iter_frontmatter_strings(item))
    elif isinstance(obj, dict):
        for val in obj.values():
            out.extend(_iter_frontmatter_strings(val))
    return out


def _section_verdicts(text: str) -> list[str]:
    verdicts: list[str] = []
    in_verdict = False
    for line in text.splitlines():
        if re.match(r"^#{1,2}\s", line):
            in_verdict = bool(re.match(r"^##\s+6\.\s", line))
        elif in_verdict:
            # Only the declared value counts, not the template's list of choices.
            plain = line.strip().lstrip("-+* ").replace("**", "").replace("`", "")
            label = re.match(r"(?i)^(status|estado)\s*:\s*(\S*)", plain)
            if label:
                verdicts.append(label.group(2))
            elif plain in ALL_VALID_STATUSES:
                verdicts.append(plain)
    return verdicts


def _validate_body(
    file_label: str,
    body: str,
    data: dict[str, Any],
    status: str | None,
    max_words: int,
    allow_placeholders: bool,
) -> tuple[list[dict[str, str]], int]:
    findings: list[dict[str, str]] = []
    no_fences = _strip_fenced_code(body)
    word_count = len([w for w in no_fences.split() if w])

    for num in REQUIRED_SECTIONS:
        pattern = re.compile(rf"^##\s+{num}\.\s+\S", re.MULTILINE)
        if not pattern.search(no_fences):
            findings.append(_finding(
                file_label,
                "SECTION",
                f"missing required section heading '## {num}. ...'",
            ))

    if status:
        equivalents = STATUS_EQUIVALENTS[status]
        verdicts = _section_verdicts(no_fences)
        if not verdicts or any(value not in equivalents for value in verdicts):
            findings.append(_finding(file_label, "GATE_CONSISTENCY",
                                     f"section 6 must declare a verdict matching {status}"))

    for marker in ("IN-SCOPE", "OUT-OF-SCOPE"):
        if marker not in no_fences:
            findings.append(_finding(
                file_label,
                "SCOPE",
                f"body must explicitly declare '{marker}'",
            ))

    if not allow_placeholders:
        clean_body = _strip_all_code(body)
        found_ph: list[str] = []
        for s in _iter_frontmatter_strings(data):
            for m in _PLACEHOLDER_RE.finditer(s):
                if _is_placeholder_match(m.group(1)):
                    found_ph.append(m.group(0))
        for m in _PLACEHOLDER_RE.finditer(clean_body):
            if _is_placeholder_match(m.group(1)):
                found_ph.append(m.group(0))
        if found_ph:
            sample = ", ".join(dict.fromkeys(found_ph[:5]))
            findings.append(_finding(
                file_label,
                "PLACEHOLDER",
                f"unresolved placeholder(s) found: {sample}",
            ))

    if word_count > max_words:
        findings.append(_finding(
            file_label,
            "LENGTH",
            f"body has {word_count} words (exceeds max_words={max_words}); move details into Evidence Annexes",
            level="WARNING",
        ))

    return findings, word_count


def _validate_links_and_index(
    file_label: str,
    src_abs: str,
    text: str,
    kb_abs: str,
) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []

    for target in _extract_links(text):
        resolved, inside = _resolve_link(src_abs, target, kb_abs)
        if resolved is None or not inside:
            continue
        if not os.path.exists(resolved):
            findings.append(_finding(
                file_label,
                "LINK",
                f"broken internal link: {target} -> does not exist",
            ))
            continue
        if os.path.isdir(resolved):
            continue
        ext = os.path.splitext(resolved)[1].lower()
        if ext != ".md":
            findings.append(_finding(
                file_label,
                "LINK",
                f"internal link to non-.md file under knowledge/: {target} ({ext}); move evidence outside knowledge/",
            ))

    index_abs = os.path.join(kb_abs, INDEX_NAME)
    if not os.path.isfile(index_abs):
        findings.append(_finding(file_label, "ORPHAN", "missing knowledge/index.md"))
    elif os.path.abspath(src_abs) != os.path.abspath(index_abs):
        try:
            with open(index_abs, "r", encoding="utf-8-sig") as fh:
                index_text = fh.read()
        except (OSError, UnicodeDecodeError) as exc:
            findings.append(_finding(file_label, "IO", f"could not read index.md: {exc}"))
            return findings

        reachable: set[str] = {os.path.abspath(index_abs)}
        for target in _extract_links(index_text):
            resolved, inside = _resolve_link(index_abs, target, kb_abs)
            if resolved is None or not inside:
                continue
            if os.path.isfile(resolved):
                reachable.add(os.path.abspath(resolved))
            elif os.path.isdir(resolved):
                for entry in sorted(os.listdir(resolved)):
                    if entry.lower().endswith(".md"):
                        reachable.add(os.path.abspath(os.path.join(resolved, entry)))

        if os.path.abspath(src_abs) not in reachable:
            findings.append(_finding(
                file_label,
                "ORPHAN",
                "node is not reachable from knowledge/index.md (link directly or via its folder)",
            ))

    return findings


def _validate_contracts_gate(
    file_label: str,
    status_str: str | None,
    contracts_dir: str,
) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    if status_str not in VALID_STATUSES_DENIED:
        return findings
    if not os.path.isdir(contracts_dir):
        findings.append(_finding(file_label, "IO", f"contracts directory not found: {contracts_dir}"))
        return findings

    for name in sorted(os.listdir(contracts_dir)):
        if not name.lower().endswith(".md") or name.upper().startswith("TEMPLATE-"):
            continue
        c_path = os.path.join(contracts_dir, name)
        if not os.path.isfile(c_path):
            continue
        try:
            with open(c_path, "r", encoding="utf-8-sig") as fh:
                c_text = fh.read()
        except (OSError, UnicodeDecodeError) as exc:
            findings.append(_finding(file_label, "IO", f"could not read contract {name}: {exc}"))
            continue
        c_data, _, _ = parse_frontmatter(c_text)
        if c_data is None:
            findings.append(_finding(file_label, "GATE_BLOCKED",
                                     f"contract '{name}' lacks frontmatter declaring draft status"))
            continue
        c_status = str(c_data.get("status", "")).strip().lower()
        if c_status != "draft":
            findings.append(_finding(
                file_label,
                "GATE_BLOCKED",
                f"MVC is {status_str}, but contract '{name}' has status={c_data.get('status')!r} (only 'draft' allowed)",
            ))

    return findings


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def validate_mvc_file(
    file_path: str,
    *,
    max_words: int = 800,
    allow_placeholders: bool = False,
    knowledge_dir: str | None = None,
    contracts_dir: str | None = None,
) -> tuple[list[dict[str, str]], dict[str, Any]]:
    src_abs = os.path.abspath(file_path)
    file_label = os.path.basename(file_path)
    findings: list[dict[str, str]] = []
    meta: dict[str, Any] = {"file": file_path, "words": 0, "status": None, "bom": False}

    try:
        with open(src_abs, "rb") as fh:
            raw_bytes = fh.read()
    except OSError as exc:
        findings.append(_finding(file_label, "IO", f"could not read file: {exc}"))
        return findings, meta

    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        meta["bom"] = True
        findings.append(_finding(
            file_label,
            "BOM",
            "file starts with UTF-8 BOM (breaks KDD validate_okf.py); save as UTF-8 without BOM",
            level="WARNING",
        ))

    try:
        text = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        findings.append(_finding(file_label, "ENCODING", f"file is not valid UTF-8: {exc}"))
        return findings, meta

    data, body, fm_lines = parse_frontmatter(text)
    if data is None:
        findings.append(_finding(
            file_label,
            "FM",
            "YAML frontmatter not found or not delimited by '---'",
        ))
        return findings, meta

    findings.extend(_validate_okf_frontmatter(file_label, data, fm_lines))
    mvc_findings, status_str = _validate_mvc_frontmatter(
        file_label, data, allow_placeholders=allow_placeholders
    )
    findings.extend(mvc_findings)
    meta["status"] = status_str

    body_findings, word_count = _validate_body(
        file_label, body, data, status_str, max_words=max_words, allow_placeholders=allow_placeholders
    )
    findings.extend(body_findings)
    meta["words"] = word_count

    kb_abs = _find_knowledge_root(src_abs, knowledge_dir)
    if kb_abs is not None:
        findings.extend(_validate_links_and_index(file_label, src_abs, text, kb_abs))

    if contracts_dir:
        findings.extend(_validate_contracts_gate(file_label, status_str, contracts_dir))

    findings.sort(key=lambda f: (f["level"], f["rule"], f["msg"]))
    return findings, meta


def _collect_targets(target: str) -> list[str]:
    if os.path.isfile(target):
        return [target]
    targets: list[str] = []
    for dirpath, _dirs, files in os.walk(target):
        for name in sorted(files):
            if name.lower().endswith(".md") and name.lower() != INDEX_NAME:
                targets.append(os.path.join(dirpath, name))
    return sorted(targets)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate Minimum Viable Context (MVC / CMV) v2.0 nodes."
    )
    parser.add_argument("target", help="Path to an MVC/CMV Markdown file or directory.")
    parser.add_argument("--max-words", type=int, default=800, help="Max body word count (default: 800).")
    parser.add_argument("--allow-placeholders", action="store_true", help="Allow <placeholder> tokens.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures (exit 1).")
    parser.add_argument("--knowledge-dir", default=None, help="Explicit OKF knowledge root directory.")
    parser.add_argument("--contracts-dir", default=None, help="Optional KDD contracts directory.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output.")
    args = parser.parse_args(argv)

    if args.max_words <= 0:
        print("ERROR: --max-words must be a positive integer", file=sys.stderr)
        return 2

    if not os.path.exists(args.target):
        print(f"ERROR: path does not exist: {args.target}", file=sys.stderr)
        return 2

    targets = _collect_targets(args.target)
    if not targets:
        print(f"ERROR: no Markdown files found at: {args.target}", file=sys.stderr)
        return 2

    all_findings: list[dict[str, str]] = []
    file_reports: list[dict[str, Any]] = []
    for path in targets:
        findings, meta = validate_mvc_file(
            path,
            max_words=args.max_words,
            allow_placeholders=args.allow_placeholders,
            knowledge_dir=args.knowledge_dir,
            contracts_dir=args.contracts_dir,
        )
        all_findings.extend(findings)
        file_reports.append(meta)

    errors = [f for f in all_findings if f["level"] == "ERROR"]
    warnings = [f for f in all_findings if f["level"] == "WARNING"]
    passed = (len(errors) == 0) and (not args.strict or len(warnings) == 0)

    if args.json:
        payload = {
            "files": file_reports,
            "summary": {
                "file_count": len(targets),
                "errors": len(errors),
                "warnings": len(warnings),
                "strict": args.strict,
            },
            "findings": all_findings,
            "passed": passed,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        if all_findings:
            for f in all_findings:
                print(f"{f['level']} [{f['rule']}] {f['file']}: {f['msg']}")
        else:
            print("OK: all MVC/CMV nodes conform to v2.0")
        word_info = ", ".join(f"{os.path.basename(r['file'])}={r['words']}w" for r in file_reports)
        print(
            f"\nSummary: {len(errors)} error(s), {len(warnings)} warning(s) "
            f"in {len(targets)} file(s) ({word_info})"
        )

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
