#!/usr/bin/env python3
"""Marketplace guard: standards + leak scan (no employer or company information, no secrets).

Run from the repo root:  python3 scripts/validate.py            (every file a push could publish)
                         python3 scripts/validate.py --staged   (only files staged for commit)
Exit code 0 = clean, 1 = at least one ERROR.

Private terms (employer, product, client, partner, people names) must NEVER be written into this
public repo, not even here. Put them, one regex per line, in `.leak-denylist.local` at the repo root
(git-ignored). This script reads that file if it exists, and from a linked worktree it reads the
main checkout's copy.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# Anyone may contribute under their own name. Personal and GitHub addresses are fine anywhere; an address at
# any other domain is treated as a possible employer address and blocked (CLAUDE.md rule 3).
PERSONAL_DOMAINS = r"(gmail|googlemail|outlook|hotmail|live|yahoo|icloud|me|proton|protonmail|pm)\.(com|me)|users\.noreply\.github\.com|github\.com"
# noreply@ / no-reply@ addresses (bots, tool attribution trailers) are no one's identity, at any domain.
PERSONAL_EMAIL = re.compile(rf"^(no-?reply@[^@\s]+|[^@\s]+@({PERSONAL_DOMAINS}))$", re.I)

SKIP_DIRS = {".git", "node_modules", "dist", "build", "test-results", "reports"}
TEXT_EXT = {".md", ".json", ".yml", ".yaml", ".ts", ".tsx", ".js", ".mjs", ".cjs", ".py", ".css",
            ".svg", ".txt", ".html", ".sh", ".example", ""}
SKIP_FILES = {"package-lock.json", "THIRD_PARTY_NOTICES.txt", "cli.mjs"}

# Generic leak patterns that are safe to publish (they name no one).
GENERIC_LEAKS = [
    (rf"(?<![A-Za-z0-9._%+-])(?!no-?reply@)[A-Za-z0-9._%+-]+@(?![A-Za-z0-9.-]*example\.(com|org|net|test)\b)(?!({PERSONAL_DOMAINS})\b)[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.(?!md\b|ts\b|js\b|json\b|test\b|invalid\b|localhost\b)[a-z]{{2,}}\b",
     "email address at a non-personal domain (possibly an employer's)"),
    (r"dev\.azure\.com/(?!your-org\b|\$\{|<|\{)[A-Za-z0-9_-]+", "hardcoded Azure DevOps org URL"),
    (r"\b(?!0{8}-0{4}-0{4}-0{4}-0{12})[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
     "GUID (project / tenant / work-item ids must be placeholders)"),
    (r"(?i)\b(pat|token|secret|password|api[_-]?key)\s*[:=]\s*['\"][^'\"<>{}$]{12,}['\"]", "possible hardcoded secret"),
    (r"\bCustom\.(?!Example\b)[A-Z][A-Za-z0-9_]+", "org-specific custom field reference name (discover it into the profile instead)"),
    (r"(?i)C:\\\\?Users\\\\?[A-Za-z0-9._-]+|/Users/[a-z0-9._-]+/|/home/(?!(user|u|me|runner|node)/)[a-z0-9._-]+/", "personal filesystem path"),
]


def sh(*args):
    return subprocess.run(args, capture_output=True, text=True).stdout


def denylist_path():
    """This checkout's denylist, else the main checkout's: the file is git-ignored, so linked worktrees lack it."""
    here = os.path.join(ROOT, ".leak-denylist.local")
    common = sh("git", "rev-parse", "--git-common-dir").strip()
    main = os.path.join(os.path.dirname(os.path.abspath(common)), ".leak-denylist.local") if common else here
    return next((p for p in (here, main) if os.path.exists(p)), None)


def load_denylist():
    p = denylist_path()
    if not p:
        return []
    out = []
    for line in open(p, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            out.append((r"(?i)" + line, "private term from .leak-denylist.local"))
    return out


def files(staged):
    if staged:
        return [f for f in sh("git", "diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines() if os.path.isfile(f)]
    # Only what a push can publish: tracked files plus untracked ones git does not ignore.
    listed = [f for f in sh("git", "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0") if os.path.isfile(f)]
    if listed:
        return listed
    # Not a git checkout (e.g. a downloaded archive): over-scan the disk rather than pass on nothing.
    out = []
    for d, dirs, fs in os.walk("."):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        # In a git worktree or submodule, .git is a file holding an absolute path, not a folder.
        for f in (x for x in fs if x != ".git"):
            out.append(os.path.relpath(os.path.join(d, f)))
    return out


errors, warnings = [], []
def err(f, m): errors.append(f"ERROR  {f}: {m}")
def warn(f, m): warnings.append(f"WARN   {f}: {m}")


def frontmatter(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    if not m:
        return None, s
    import yaml  # PyYAML
    try:
        return yaml.safe_load(m.group(1)) or {}, s
    except Exception as e:  # noqa
        err(path, f"frontmatter is not valid YAML ({str(e).splitlines()[0]})")
        return {}, s


def check_skill(path):
    fm, body = frontmatter(path)
    if fm is None:
        return err(path, "missing YAML frontmatter")
    name, desc = fm.get("name"), fm.get("description") or ""
    folder = os.path.basename(os.path.dirname(path))
    if name != folder: err(path, f"name '{name}' must equal folder '{folder}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name or "")) or len(str(name)) > 64:
        err(path, "name must be lowercase-hyphen, max 64 chars")
    if not desc: err(path, "description is required")
    if len(desc) > 1024: err(path, f"description is {len(desc)} chars (max 1024)")
    if re.search(r"[<>]", desc): err(path, "description must not contain < or >")
    if body.count("\n") > 500: warn(path, "SKILL.md over 500 lines; move detail into references/")
    # sibling references must stay inside the plugin
    plugin_dir = path.split("/skills/")[0]
    own = set(os.listdir(os.path.join(plugin_dir, "skills")))
    all_skills = {os.path.basename(os.path.dirname(p)) for p in all_skill_files}
    for other in sorted(all_skills - own):
        if re.search(rf"`{re.escape(other)}`", body):
            err(path, f"references skill `{other}` from another plugin")
    for ghost in ("storyteller",):
        if ghost in body: err(path, f"references non-existent skill `{ghost}`")


def check_agent(path):
    fm, _ = frontmatter(path)
    if fm is None: return err(path, "missing YAML frontmatter")
    for k in ("name", "description"):
        if not fm.get(k): err(path, f"agent needs '{k}'")
    if fm.get("name") and fm["name"] != os.path.splitext(os.path.basename(path))[0]:
        warn(path, "agent name differs from file name")
    if len(fm.get("description") or "") > 1024: warn(path, "agent description over 1024 chars")


def check_command(path):
    fm, _ = frontmatter(path)
    if fm is None: return err(path, "missing YAML frontmatter")
    if not fm.get("description"): err(path, "command needs 'description'")


def check_json(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa
        return err(path, f"invalid JSON ({e})")
    base = os.path.basename(path)
    if path.endswith(".claude-plugin/plugin.json"):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.get("name", "")): err(path, "plugin name must be kebab-case")
        if not re.fullmatch(r"\d+\.\d+\.\d+", d.get("version", "")): err(path, "version must be semver x.y.z")
        if not d.get("description"): err(path, "description required")
        a = d.get("author", {})
        if not isinstance(a, dict) or not a.get("name"):
            err(path, "author.name required")
        elif a.get("email") and not PERSONAL_EMAIL.match(a["email"]):
            err(path, "author.email must be a personal or GitHub address, never a work one")
        for dep in d.get("dependencies", []):
            dn = dep if isinstance(dep, str) else dep.get("name", "")
            dn = dn.split("@")[0]
            if not os.path.isdir(os.path.join("plugins", dn)):
                err(path, f"dependency '{dn}' is not a plugin in this marketplace")
        pdir = os.path.dirname(os.path.dirname(path))
        if not os.path.isfile(os.path.join(pdir, ".claude-plugin", "icon.png")) and not d.get("icon"):
            err(path, "missing .claude-plugin/icon.png (512-2048 px square PNG)")
        if os.path.isfile(os.path.join(pdir, ".mcp.json")) and not d.get("network", {}).get("hosts"):
            err(path, "has an .mcp.json but no network.hosts")
        if d.get("name", "").startswith("connector-"):
            extra = [x for x in ("skills", "agents", "commands", "hooks") if os.path.isdir(os.path.join(os.path.dirname(os.path.dirname(path)), x))]
            if extra: err(path, f"connector plugins hold only an .mcp.json, found {extra}")
    if path.endswith(".claude-plugin/marketplace.json"):
        oe = d.get("owner", {}).get("email")
        if oe and not PERSONAL_EMAIL.match(oe):
            err(path, "owner.email must be a personal or GitHub address, never a work one")
        names = set()
        for p in d.get("plugins", []):
            if p["name"] in names: err(path, f"duplicate plugin {p['name']}")
            names.add(p["name"])
            if not os.path.isdir(p["source"]): err(path, f"source {p['source']} missing")
    if base == ".mcp.json":
        extra = set(d) - {"mcpServers"}
        if extra: err(path, f"only 'mcpServers' allowed at top level, found {sorted(extra)}")
        for n, srv in d.get("mcpServers", {}).items():
            if srv.get("command") == "cmd": err(path, f"server '{n}' uses a Windows-only 'cmd' launcher; use npx")
            args = " ".join(a for a in srv.get("args", []) if not re.match(r"https?://", a))  # remote URLs are not packages
            for pkg in re.findall(r"(@?[a-z0-9][\w.-]*/?[\w.-]*@[\w.^~-]+|@?[a-z0-9][\w.-]*/[\w.-]+)(?=\s|$)", args):
                if "@" not in pkg.lstrip("@"): warn(path, f"server '{n}' package '{pkg}' is not version-pinned")
            for k, v in (srv.get("env") or {}).items():
                if v and "${" not in str(v) and re.search(r"://|\.com|\.net|org|project|tenant", str(v), re.I):
                    err(path, f"server '{n}' env {k} hardcodes an org-specific value; use ${{VAR}} expansion")


def scan_leaks(path, patterns):
    if os.path.basename(path) in SKIP_FILES or os.path.splitext(path)[1] not in TEXT_EXT:
        return
    if path.startswith("scripts/validate.py"):
        return
    try:
        text = open(path, encoding="utf-8").read()
    except Exception:  # noqa
        return
    for rx, why in patterns:
        for m in re.finditer(rx, text):
            line = text.count("\n", 0, m.start()) + 1
            err(f"{path}:{line}", f"{why}: '{m.group(0)[:60]}'")


def check_commits(staged, patterns):
    """Unpushed commits: any contributor and any trailer, but no work address and no private terms."""
    if staged:
        return
    upstream = sh("git", "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}").strip() or "origin/main"
    for line in sh("git", "log", f"{upstream}..HEAD", "--format=%h|%ae|%ce|%B%x00").split("\x00"):
        line = line.strip()
        if not line: continue
        h, ae, ce, msg = line.split("|", 3)
        for mail in {ae, ce}:
            if not PERSONAL_EMAIL.match(mail):
                err(f"commit {h}", f"author/committer email '{mail}' is not a personal or GitHub address")
        if re.search(r"claude\.ai/code/session_", msg):
            err(f"commit {h}", "message links a private session")
        for rx, why in patterns:
            if re.search(rx, msg):
                err(f"commit {h}", f"message: {why}")


def check_mcp_consistency():
    """A server key bundled by several plugins must have one identical definition (so it starts once)."""
    seen = {}
    for p in sorted(os.listdir("plugins")):
        f = os.path.join("plugins", p, ".mcp.json")
        if not os.path.isfile(f):
            continue
        try:
            servers = json.load(open(f, encoding="utf-8")).get("mcpServers", {})
        except Exception:  # noqa
            continue
        for key, spec in servers.items():
            canon = json.dumps(spec, sort_keys=True)
            if key in seen and seen[key][1] != canon:
                err(f, f"server '{key}' differs from the definition in plugins/{seen[key][0]}/.mcp.json")
            seen.setdefault(key, (p, canon))


staged = "--staged" in sys.argv
all_skill_files = [os.path.join(d, "SKILL.md") for d, _, fs in os.walk("plugins") if "SKILL.md" in fs and "node_modules" not in d]
patterns = GENERIC_LEAKS + load_denylist()
if not denylist_path():
    warn(".leak-denylist.local", "missing here and in the main checkout: private-term scan skipped (create it locally, never commit it)")

for f in files(staged):
    f = f.replace(os.sep, "/")
    if f.endswith("/SKILL.md"): check_skill(f)
    elif re.search(r"plugins/[^/]+/agents/[^/]+\.md$", f): check_agent(f)
    elif re.search(r"plugins/[^/]+/commands/[^/]+\.md$", f): check_command(f)
    if f.endswith(".json") and "node_modules" not in f and "/.vscode/" not in f and not f.endswith("package-lock.json"):
        check_json(f)  # .vscode/*.json is JSONC (comments allowed) and skipped
    scan_leaks(f, patterns)
check_mcp_consistency()
check_commits(staged, patterns)

for w in warnings: print(w)
for e in errors: print(e)
print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
