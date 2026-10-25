#!/usr/bin/env python3
"""Build evidence-linked candidates from explicit conversation snapshots; no scoring."""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

VERSION = "1.2"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def instant(value):
    if value is None:
        return None
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return datetime.fromtimestamp(value / 1000 if abs(value) >= 100_000_000_000 else value, timezone.utc)
    if not isinstance(value, str):
        raise ValueError("Timestamp must be Unix seconds/milliseconds or timezone-aware ISO")
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("ISO timestamps must include timezone")
    return result.astimezone(timezone.utc)


def message_text(item):
    text = item.get("text", "")
    if "text" in item and not isinstance(text, str):
        raise ValueError("Message text must be a string")
    content = item.get("content", [])
    if not isinstance(content, list):
        raise ValueError("Message content must be a list")
    parts, ignored_nontext = [], 0
    for part in content:
        if not isinstance(part, dict) or not isinstance(part.get("type"), str) or not part["type"]:
            raise ValueError("Content blocks must be objects with a nonempty string type")
        if part["type"] == "text":
            if not isinstance(part.get("text"), str):
                raise ValueError("Text content blocks must contain a string text field")
            parts.append(part["text"])
        else:
            ignored_nontext += 1
    return (text if "text" in item else "\n".join(parts)), ignored_nontext


def request_text(messages):
    for message in reversed(messages):
        excerpt = message["excerpt"]
        if excerpt["truncated"]:
            return excerpt["text"] + "\n[truncated; use evidence_refs]"
        return excerpt["text"]
    return ""


def clip(text, limit):
    return {"text": text[:limit], "truncated": len(text) > limit, "original_chars": len(text)}


def overlap(begin, finish, start, end):
    if begin and end and begin >= end:
        return False
    if finish and start and finish <= start:
        return False
    return True


def collect(input_dir, start=None, end=None, excerpt_chars=800, path_mode="relative"):
    if start and end and start >= end:
        raise ValueError("start must be earlier than end")
    if path_mode not in ("relative", "absolute"):
        raise ValueError("path_mode must be 'relative' or 'absolute'")
    sources, turns, seen_messages = [], {}, {}
    quality = {"duplicate_turns": 0, "duplicate_messages": 0, "missing_message_ids": 0,
               "unknown_time_turns": 0, "open_turns": 0, "boundary_overlap_turns": 0,
               "source_pages_incomplete": [], "ignored_nontext_content_blocks": 0, "warnings": [
                   "Candidates are unreviewed, not unique tasks or semantic scores.",
                   "Time filtering uses turn intervals, not individual message timestamps.",
                   "Source exports may omit tool traces or truncate original messages."]}
    files = sorted(Path(input_dir).glob("*.json"))
    if not files:
        raise ValueError("No *.json snapshot files in input directory")
    input_root = Path(input_dir).resolve()
    for source in files:
        raw = source.read_bytes()
        data = json.loads(raw.decode("utf-8-sig"))
        if not isinstance(data, dict) or not isinstance(data.get("thread"), dict) or not data["thread"].get("id") or not isinstance(data.get("turns"), list):
            raise ValueError(f"Unsupported snapshot schema: {source.name}")
        thread_id = str(data["thread"]["id"])
        title = data["thread"].get("title", "")
        if not isinstance(title, str):
            raise ValueError(f"Thread title must be a string: {source.name}")
        page = data.get("page")
        if page is None:
            page = {}
        if not isinstance(page, dict):
            raise ValueError(f"Snapshot page must be an object: {source.name}")
        if path_mode == "relative":
            try:
                source_path = str(source.resolve().relative_to(input_root))
            except ValueError:
                source_path = source.name
        else:
            source_path = str(source.resolve())
        source_ref = {"path": source_path, "sha256": digest(raw),
                      "captured_at": data.get("captured_at"), "export_scope": data.get("export_scope", "unknown"),
                      "has_more": page.get("hasMore", "unknown")}
        sources.append(source_ref)
        if source_ref["has_more"] is not False:
            quality["source_pages_incomplete"].append(source_ref["path"])
        captured = instant(data.get("captured_at"))
        for turn in data["turns"]:
            if not isinstance(turn, dict):
                raise ValueError(f"Turn must be an object: {source.name}")
            if not turn.get("id") or not isinstance(turn.get("items"), list):
                raise ValueError(f"Turn must have id and items: {source.name}")
            key = (thread_id, str(turn["id"]))
            begin = instant(turn.get("startedAt"))
            completed = instant(turn.get("completedAt"))
            finish = completed or captured
            # An open turn depends on its snapshot capture time for window filtering.
            encoded = canonical({"turn": turn, "effective_end": finish.isoformat() if finish else None})
            if key in turns:
                if turns[key]["canonical"] != encoded:
                    raise ValueError(f"Conflicting turn ID: {key}; choose one explicit snapshot")
                quality["duplicate_turns"] += 1
                continue
            if begin and finish and finish < begin:
                raise ValueError(f"Turn ends before it starts: {key}")
            turns[key] = {"canonical": encoded, "begin": begin, "finish": finish,
                          "thread_id": thread_id, "turn_id": key[1], "title": title,
                          "included": overlap(begin, finish, start, end), "open": completed is None,
                          "messages": []}
            entry = turns[key]
            if entry["included"]:
                quality["open_turns"] += int(entry["open"])
                quality["unknown_time_turns"] += int(begin is None or finish is None)
                quality["boundary_overlap_turns"] += int(bool((start and begin and begin < start) or (end and finish and finish >= end)))
            for index, item in enumerate(turn["items"]):
                if not isinstance(item, dict):
                    raise ValueError(f"Message must be an object: {source.name}")
                kind = item.get("type")
                if kind != "userMessage" and not (kind == "agentMessage" and item.get("phase") in ("final_answer", "final")):
                    continue
                item_id = item.get("id")
                if item_id:
                    message_key = (thread_id, str(item_id))
                    item_encoded = canonical(item)
                    if message_key in seen_messages:
                        if seen_messages[message_key] != item_encoded:
                            raise ValueError(f"Conflicting message ID: {message_key}")
                        quality["duplicate_messages"] += 1
                        continue
                    seen_messages[message_key] = item_encoded
                else:
                    quality["missing_message_ids"] += 1
                body, ignored_nontext = message_text(item)
                quality["ignored_nontext_content_blocks"] += ignored_nontext
                injected = body.lstrip().startswith(("# AGENTS.md instructions", "<environment_context>", "<INSTRUCTIONS>"))
                if not body.strip():
                    continue
                ref = {"source_path": source_ref["path"], "source_sha256": source_ref["sha256"],
                       "thread_id": thread_id, "turn_id": key[1], "message_id": item_id,
                       "item_index": index, "stable_id": bool(item_id)}
                entry["messages"].append({"kind": kind, "excerpt": clip(body, excerpt_chars), "ref": ref,
                                          "injected_context_candidate": injected, "body_ends_with_question": body.rstrip().endswith(("?", "？")),
                                          "in_window": entry["included"]})
    ordered = sorted(turns.values(), key=lambda t: (t["thread_id"], t["begin"] or datetime.min.replace(tzinfo=timezone.utc), t["turn_id"]))
    thread_messages = {}
    for turn in ordered:
        thread_messages.setdefault(turn["thread_id"], []).extend(turn["messages"])
    ambiguous_threads = set()
    starts_by_thread = {}
    for turn in ordered:
        starts = starts_by_thread.setdefault(turn["thread_id"], set())
        if turn["begin"] is None or turn["begin"] in starts:
            ambiguous_threads.add(turn["thread_id"])
        starts.add(turn["begin"])
    quality["ambiguous_order_threads"] = sorted(ambiguous_threads)
    cards = []
    for turn in ordered:
        if not turn["included"]:
            continue
        messages = turn["messages"]
        if not messages:
            continue
        finals = [m for m in messages if m["kind"] == "agentMessage"]
        for final in finals or [None]:
            pos = messages.index(final) if final else len(messages)
            requests = [m for m in messages[:pos] if m["kind"] == "userMessage"
                        and not m["injected_context_candidate"]]
            context_messages = [m for m in messages[:pos] if m["kind"] == "userMessage"
                                and m["injected_context_candidate"]]
            following = None
            feedback_order_basis = "no_delivery"
            if final:
                # Within-turn item order remains usable even when timestamps are missing.
                following = next((m for m in messages[pos + 1:] if m["kind"] == "userMessage"
                                  and not m["injected_context_candidate"]), None)
                if following:
                    feedback_order_basis = "same_turn_item_order"
                elif turn["thread_id"] in ambiguous_threads:
                    feedback_order_basis = "unknown_turn_order"
                else:
                    sequence = thread_messages[turn["thread_id"]]
                    offset = next(i for i, m in enumerate(sequence) if m is final)
                    following = next((m for m in sequence[offset + 1:] if m["kind"] == "userMessage"
                                      and not m["injected_context_candidate"]), None)
                    feedback_order_basis = "turn_start_order" if following else "no_followup"
            key = [turn["thread_id"], turn["turn_id"], final["ref"]["message_id"] or final["ref"]["item_index"] if final else "open"]
            looks_like_question = bool(final and final["body_ends_with_question"])
            last_user_message = request_text(requests)
            cards.append({"task_id": digest(canonical(key).encode())[:20], "thread_id": turn["thread_id"],
                          "turn_id": turn["turn_id"], "title": turn["title"], "chain_id": None,
                          "time_basis": "turn_interval", "started_at": turn["begin"].isoformat() if turn["begin"] else None,
                          "interval_end": turn["finish"].isoformat() if turn["finish"] else None,
                          "open_turn": turn["open"], "requests": requests, "context_messages": context_messages,
                          "last_user_message": last_user_message,
                          "delivery": final, "delivery_looks_like_question": looks_like_question,
                          "next_feedback_candidate": following, "feedback_order_basis": feedback_order_basis, "score": None, "attribution": "unknown", "status": "unreviewed"})
    quality.update({"source_files": len(sources), "unique_turns": len(turns),
                    "included_turns": sum(t["included"] for t in ordered), "candidate_cards": len(cards),
                    "truncated_excerpts": sum(m["excerpt"]["truncated"] for t in ordered for m in t["messages"]),
                    "question_like_deliveries": sum(c["delivery_looks_like_question"] for c in cards),
                    "path_mode": path_mode})
    return sources, cards, quality


def write_outputs(out_dir, sources, cards, quality, start, end, excerpt_chars, path_mode):
    def json_text(value):
        return json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    lines = ["# Unreviewed delivery candidates", "", "Scores are unknown. Merge task chains and inspect original evidence before drawing conclusions.", ""]
    for card in cards:
        title = card["title"].replace("\n", " ").replace("\r", " ")
        lines.append(f'- {card["task_id"]}: {title} | turn={card["turn_id"]} | score=null | open={card["open_turn"]}')
    outputs = {
        "task-candidates.jsonl": "".join(canonical(c) + "\n" for c in cards),
        "quality.json": json_text(quality),
        "index.md": "\n".join(lines) + "\n",
    }
    payloads = {name: text.encode("utf-8") for name, text in outputs.items()}
    manifest = json_text({"schema_version": VERSION, "status": "complete", "source_manifest": sources,
                          "window": {"start": start.isoformat() if start else None, "end_exclusive": end.isoformat() if end else None},
                          "excerpt_chars": excerpt_chars, "path_mode": path_mode,
                          "artifacts_sha256": {name: digest(data) for name, data in payloads.items()}}).encode("utf-8")
    target = Path(out_dir)
    target.mkdir(parents=True, exist_ok=False)
    for name, data in payloads.items():
        (target / name).write_bytes(data)
    # Missing manifest means incomplete output after an I/O failure; never claim success.
    (target / "manifest.json").write_bytes(manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--start")
    parser.add_argument("--end")
    parser.add_argument("--excerpt-chars", default=800, type=int)
    parser.add_argument("--path-mode", choices=("relative", "absolute"), default="relative")
    args = parser.parse_args()
    try:
        if args.out.exists():
            raise ValueError("Output directory already exists; choose a new run directory")
        if not 80 <= args.excerpt_chars <= 20000:
            raise ValueError("excerpt-chars must be between 80 and 20000")
        start, end = instant(args.start), instant(args.end)
        sources, cards, quality = collect(args.input, start, end, args.excerpt_chars, args.path_mode)
        write_outputs(args.out, sources, cards, quality, start, end, args.excerpt_chars, args.path_mode)
        print(json.dumps({"status": "complete", "cards": len(cards), "out": str(args.out)}, ensure_ascii=False))
    except (ValueError, OSError, TypeError, KeyError, OverflowError) as exc:
        print(f"Index failed: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
