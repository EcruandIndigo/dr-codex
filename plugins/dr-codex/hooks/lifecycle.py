#!/usr/bin/env python3
"""Optional, advisory Codex lifecycle cues. See hooks/README.md."""
import hashlib
import json
import os
import re
import stat
import sys
import time
from contextlib import ExitStack

try:
    import fcntl
except ImportError:  # Stateful cues are available only on supported POSIX hosts.
    fcntl = None

EVENTS = frozenset(("SessionStart", "UserPromptSubmit", "PostToolUse", "Stop"))
ROLES = {
    "Explorer": "Frame the next milestone and the smallest practical experiment.",
    "Architect": "Name the changed boundary and its main tradeoff.",
    "Debugger": "Verify the first concrete failure before retrying.",
    "Curator": "Prefer one verified capability that fills the actual gap.",
    "Trail Guide": "Reconnect the last verified checkpoint to the current request.",
    "Night Watchman": "Lead with the most consequential verified finding, if any. Preserve the requested coverage.",
    "Vacationer": "Give a short, factual wrap-up and leave optional work optional.",
}
ROLE_NAME = {name.casefold(): name for name in ROLES}
INVOCATION = re.compile(
    r"^\$(?:dr-codex:)?dr-codex(-verification|-persona)?(?=\s|:\s|$):?\s*", re.I,
)
DIRECTIVE = re.compile(r"^dr\.? codex\s+(?:persona|role)\s*:\s*", re.I)
SELECTION = re.compile(r"^([a-z ]{1,32})(?=[\n\r;:]|\s+[—–-]|$)", re.I)
LITERAL = re.compile(r"""(?<!\w)([`'"]).*?\1(?!\w)|“.*?”|‘.*?’""")
PLAIN_TEXT = re.compile(
    r"^(?:review|check|compare|find)\s+(?:the\s+)?(?:spelling|grammar|punctuation|wording|phrase|word)\b"
    r"|^(?:how (?:do|would) (?:you|we|i) )?(?:spell|translate|rewrite|capitalize|pluralize)\b"
    r"|^plan\s+(?:\w+\s+)?(?:is|was|means|refers)\b", re.I,
)
# Match both the request and a relevant subject. A number, title or tool
# name alone is weak evidence. Only the bounded prompt head is considered.
NATURAL = (
    ("Debugger", r"^(?:debug|diagnose|investigate|trace|isolate|why|troubleshoot|assess the risk)\b"
                 r".{0,88}\b(?:fail\w*|retry|retries|errors?|regressions?|crash\w*|timeouts?|broken|"
                 r"(?:http|status|returns?|returning|response)\s+[45]\d\d)\b"
                 r"|\b(?:fail\w*|errors?|regressions?|crash\w*|timeouts?)\b.{0,80}"
                 r"\b(?:debug|diagnose|investigate|isolate|root cause|why|troubleshoot)\b"),
    ("Architect", r"^(review|compare|design|assess|decide|define|where|which|who|how)\b"
                  r".{0,72}\b(architecture|boundar\w*|topology|data flow|interfaces?|"
                  r"dependenc(?:y|ies)|responsibilities)\b"
                  r"|^(?:review|design|assess|decide|define|where|which|who|how)\b(?=.{0,76}\b(?:owns?|ownership)\b).{0,88}"
                  r"\b(?:module|component|layer|service|system|team|api|client|server|schema|package)s?\b"),
    ("Curator", r"^(?:find|compare|choose|review|audit|recommend|select|suggest|which)\b"
                r".{0,64}\b(?:skills?|tools?|plugins?|utilities|utility)\b"
                r"|\b(?:missing|lack|need|needs)\b.{0,64}\b(?:recommend|suggest|find|choose)\b"
                r".{0,32}\b(?:one|tools?|skills?|utility|plugins?)\b"
                r"|^(?:turn|make|build|create|design)\b.{0,80}\breusable (?:skill|tool)\b"),
    ("Trail Guide", r"^(resume|pick up|continue|get back to)\b.{0,84}"
                    r"\b(work|project|implementation|review|task|checkpoint|left off|handoff|progress)\b"),
    ("Explorer", r"^(?:/plan\b|plan\s+[a-z]|(?:suggest|propose|give|outline|draft|create|what should|how (?:can|should))"
                 r"\b.{0,72}\b(?:experiments?|plan|milestones?|next steps?|try first)\b)"),
)
VERIFY = re.compile(
    r"^(?:(?:apply|change|edit|fix|patch|update|implement|make)\b(?:(?!\.\s)[^!?\n]){0,100}\b(?:and|then)\s+)?"
    r"(?:verify|validate|check|confirm)\s+(?:(?:the|this|our|my)\s+)?"
    r"(?:(?:exact|final|actual|saved|updated)\s+)?(?:candidate|deliverable|release|result|patch|change|fix|artifact)s?\b",
    re.I,
)
LIMIT = 32768
MAX_SCOPES = 32
LIFETIME = 6 * 60 * 60
HEX = re.compile(r"^[0-9a-f]{64}$")


def digest(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=True, separators=(",", ":")).encode("ascii")).hexdigest()


def identifier(value, limit):
    return isinstance(value, str) and 0 < len(value) <= limit and "\x00" not in value


def context(event, message):
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": message}}


def classify_prompt(prompt):
    """Return role, explicit selection and verification intent for one prompt."""
    head = prompt[:240].lstrip()
    mention = INVOCATION.match(head)
    if mention:
        head = head[mention.end():]
    directive = DIRECTIVE.match(head)
    role = None
    if directive or (mention and (mention[1] or "").lower() == "-persona"):
        label = head[directive.end():] if directive else head
        match = SELECTION.match(label)
        role = ROLE_NAME.get(match[1].strip().casefold()) if match else None
        if role:
            task = label[match.end():].lstrip(" \t\r\n;:—–-")
            head = INVOCATION.sub("", task)
        elif directive:
            return None, True, False
    request = LITERAL.sub(" ", head)
    request = re.sub(r"^(?:please|(?:can|could|would) you(?: please)?|help me|let['’]s)\s+", "", request, flags=re.I)
    verify = bool(VERIFY.match(request))
    if role or PLAIN_TEXT.match(request):
        return role, bool(role), verify
    for role, pattern in NATURAL:
        if re.search(pattern, request, re.I):
            return role, False, verify
    return None, False, verify


def role_context(role, explicit):
    if explicit:
        message = f"Dr. Codex presentation selected for this turn: {role}. {ROLES[role]} Use original text only; deliver the requested result first."
        if role in ("Night Watchman", "Vacationer"):
            message += " This selection does not establish an idle or weekend event."
    else:
        message = f"Optional Dr. Codex lens: {role}. {ROLES[role]} Skip role labeling unless it helps; do not expand the user's scope."
    return context("UserPromptSubmit", message)


def open_private(path, flags, parent, cleanup, mode=0o600):
    fd = os.open(path, flags | os.O_NOFOLLOW | os.O_NONBLOCK, mode, dir_fd=parent)
    cleanup.callback(os.close, fd)
    meta = os.fstat(fd)
    if meta.st_uid != os.geteuid():
        raise OSError("not owned")
    if flags & os.O_DIRECTORY:
        if not stat.S_ISDIR(meta.st_mode):
            raise OSError("not a directory")
    elif not stat.S_ISREG(meta.st_mode) or meta.st_nlink != 1:
        raise OSError("not a private regular file")
    return fd, meta.st_mode


def safe_rows(raw, now):
    try:
        rows = json.loads(raw)
    except (ValueError, RecursionError):
        return {}
    if not isinstance(rows, dict):
        return {}
    out = {}
    for key, row in rows.items():
        if not HEX.fullmatch(key) or not isinstance(row, dict):
            continue
        turn = row.get("turn")
        stamp = row.get("at")
        flags = (row.get("explicit"), row.get("verify"), row.get("advised"))
        seen = row.get("fails")
        if (not isinstance(turn, str) or not HEX.fullmatch(turn)
                or type(stamp) is not int or not 0 <= now - stamp <= LIFETIME
                or any(type(flag) is not bool for flag in flags)
                or not isinstance(seen, list) or len(seen) > 3
                or not all(isinstance(v, str) and HEX.fullmatch(v) for v in seen)):
            continue
        out[key] = {"turn": turn, "at": stamp, "explicit": flags[0], "verify": flags[1],
                    "advised": flags[2], "fails": list(dict.fromkeys(seen))}
    return out


def update_state(data_root, event, payload, explicit=False, verify=False):
    if fcntl is None or not data_root or not os.path.isabs(data_root):
        return {}
    session, cwd, turn = (payload.get(k) for k in ("session_id", "cwd", "turn_id"))
    if not all(identifier(v, n) for v, n in ((session, 256), (cwd, 4096), (turn, 256))) or not os.path.isabs(cwd):
        return {}
    key = digest(session, cwd)
    turn_key = digest(session, cwd, turn)
    now = int(time.time())
    with ExitStack() as cleanup:
        root_fd, root_mode = open_private(data_root, os.O_RDONLY | os.O_DIRECTORY, None, cleanup)
        if root_mode & 0o022:
            return {}
        name = "lifecycle-v1"
        if event == "UserPromptSubmit":
            try:
                os.mkdir(name, 0o700, dir_fd=root_fd)
            except FileExistsError:
                pass
        path_fd, path_mode = open_private(name, os.O_RDONLY | os.O_DIRECTORY, root_fd, cleanup)
        if path_mode & 0o077:
            return {}
        flags = os.O_RDWR | (os.O_CREAT if event == "UserPromptSubmit" else 0)
        fd, mode = open_private("turns.json", flags, path_fd, cleanup)
        if mode & 0o077:
            return {}
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        raw = os.read(fd, LIMIT + 1)
        if len(raw) > LIMIT:
            return {}
        rows = safe_rows(raw, now)
        row = rows.get(key)
        message = None
        if event == "UserPromptSubmit":
            if row and row["turn"] == turn_key:
                return {}
            # Stable sorting uses insertion order for prompts in the same second.
            rows.pop(key, None)
            rows[key] = {"turn": turn_key, "at": now, "explicit": explicit,
                         "verify": verify, "advised": False, "fails": []}
        elif not row or row["turn"] != turn_key:
            return {}
        elif event == "Stop":
            del rows[key]
        elif row["advised"]:
            return {}
        elif payload.get("tool_name") == "apply_patch" and row["verify"]:
            message = ("A patch tool returned during the requested verification. That is not proof "
                       "of the candidate or its behavior; read back the exact affected result before "
                       "reporting success. No additional action is authorized.")
        elif payload.get("tool_name") == "Bash" and not row["explicit"]:
            reply = payload.get("tool_response")
            exit_code = reply.get("exit_code") if isinstance(reply, dict) else None
            call_id = payload.get("tool_use_id")
            if type(exit_code) is not int or not 0 < exit_code <= 255 or not identifier(call_id, 256):
                return {}
            code = digest(turn_key, call_id)
            if code in row["fails"]:
                return {}
            row["fails"].append(code)
            if len(row["fails"]) >= 3:
                message = ("Optional Dr. Codex Debugger lens: three distinct same-turn shell calls "
                           "reported structured nonzero exit codes. Inspect whether failures are "
                           "related before retrying. This is not a diagnosis and authorizes no new work.")
        else:
            return {}
        if message:
            row["advised"] = True
        bounded = dict(sorted(rows.items(), key=lambda item: item[1]["at"])[-MAX_SCOPES:])
        output = json.dumps(bounded, separators=(",", ":")).encode("ascii")
        if len(output) <= LIMIT:
            os.lseek(fd, 0, os.SEEK_SET)
            view = memoryview(output)
            while view:
                written = os.write(fd, view)
                if written == 0:
                    return {}
                view = view[written:]
            os.ftruncate(fd, len(output))
            return context(event, message) if message else {}
    return {}


def handle(event, payload, data_root):
    if not isinstance(payload, dict) or payload.get("hook_event_name") != event:
        return {}
    if event == "SessionStart":
        if payload.get("source") == "resume":
            return context(event, "If the user requests a resume, anchor the response to the last verified current-project checkpoint. A session resume does not prove user activity, completion, or authority.")
        return {}
    if event == "UserPromptSubmit":
        prompt = payload.get("prompt")
        if not isinstance(prompt, str):
            return {}
        role, explicit, verify = classify_prompt(prompt)
        try:
            update_state(data_root, event, payload, explicit, verify)
        except (OSError, ValueError, OverflowError):
            pass  # Optional state must not suppress explicit presentation or normal work.
        return role_context(role, explicit) if role else {}
    return update_state(data_root, event, payload)


def main():
    result = {}
    if len(sys.argv) == 2 and sys.argv[1] in EVENTS:
        try:
            raw = sys.stdin.buffer.read(65537)
            if len(raw) <= 65536:
                result = handle(sys.argv[1], json.loads(raw), os.environ.get("PLUGIN_DATA"))
        except (OSError, ValueError, OverflowError, RecursionError):
            pass
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
