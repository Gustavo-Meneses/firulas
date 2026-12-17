import base64
import json
import os
import urllib.error
import urllib.request
from datetime import datetime
import streamlit as st

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_DIR = os.path.join(BASE_DIR, "core")
USERS_LOCAL = os.path.join(CORE_DIR, "users.json")
ANALYTICS_LOCAL = os.path.join(CORE_DIR, "analytics.json")

DEFAULT_USERS = {"users": {}}
DEFAULT_ANALYTICS = {
    "summary": {
        "total_runs": 0,
        "victories": 0,
        "defeats": 0,
        "all_kills": 0,
        "best_score": None,
        "best_raw": None,
    },
    "per_class": {},
    "recent_runs": [],
}


# ============================================================
# CONFIGURAÇÃO GITHUB API (OPCIONAL — PARA STREAMLIT CLOUD)
# ============================================================
def _github_cfg():
    try:
        token = st.secrets.get("GITHUB_TOKEN", "")
        repo = st.secrets.get("GITHUB_REPO", "Gustavo-Meneses/firulas")
        branch = st.secrets.get("GITHUB_BRANCH", "main")
        if token and repo:
            return {"token": token, "repo": repo, "branch": branch}
    except Exception:
        pass
    return None


def _gh_request(url: str, token: str, method: str = "GET", payload: dict = None):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "DarkCastle-Ascensao",
    }
    body = None
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _read_github_json(rel_path: str, cfg: dict):
    url = f"https://api.github.com/repos/{cfg['repo']}/contents/{rel_path}?ref={cfg['branch']}"
    try:
        resp = _gh_request(url, cfg["token"], method="GET")
        raw = base64.b64decode(resp["content"]).decode("utf-8")
        return json.loads(raw), resp["sha"]
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None, None
        raise


def _write_github_json(rel_path: str, data: dict, sha: str, message: str, cfg: dict):
    url = f"https://api.github.com/repos/{cfg['repo']}/contents/{rel_path}"
    encoded = base64.b64encode(
        json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
    ).decode("ascii")
    payload = {
        "message": message,
        "content": encoded,
        "branch": cfg["branch"],
    }
    if sha:
        payload["sha"] = sha
    _gh_request(url, cfg["token"], method="PUT", payload=payload)


# ============================================================
# LEITURA E ESCRITA LOCAL + CACHE
# ============================================================
def _ensure_local_file(path: str, default_data: dict):
    os.makedirs(CORE_DIR, exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(default_data, f, ensure_ascii=False, indent=2)


def _read_local_json(path: str, default_data: dict) -> dict:
    _ensure_local_file(path, default_data)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return json.loads(json.dumps(default_data))


def _write_local_json(path: str, data: dict):
    os.makedirs(CORE_DIR, exist_ok=True)
    tmp_path = f"{path}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, path)


@st.cache_data(ttl=20, show_spinner=False)
def _load_json_cached(rel_path: str) -> dict:
    default = DEFAULT_USERS if rel_path.endswith("users.json") else DEFAULT_ANALYTICS
    local_path = USERS_LOCAL if rel_path.endswith("users.json") else ANALYTICS_LOCAL
    cfg = _github_cfg()
    if cfg:
        try:
            remote_data, _ = _read_github_json(rel_path, cfg)
            if remote_data is not None:
                _write_local_json(local_path, remote_data)
                return remote_data
        except Exception:
            pass
    return _read_local_json(local_path, default)


def _update_json(rel_path: str, default_data: dict, mutator, commit_msg: str):
    local_path = USERS_LOCAL if rel_path.endswith("users.json") else ANALYTICS_LOCAL
    cfg = _github_cfg()

    if cfg:
        for _ in range(3):  # Retry automático em caso de conflito (409)
            try:
                data, sha = _read_github_json(rel_path, cfg)
                if data is None:
                    data = json.loads(json.dumps(default_data))
                mutator(data)
                _write_github_json(rel_path, data, sha, commit_msg, cfg)
                _write_local_json(local_path, data)
                _load_json_cached.clear()
                return
            except urllib.error.HTTPError as e:
                if e.code == 409:
                    continue
                break
            except Exception:
                break

    # Fallback / modo local
    data = _read_local_json(local_path, default_data)
    mutator(data)
    _write_local_json(local_path, data)
    _load_json_cached.clear()


# ============================================================
# API PÚBLICA (MESMA ASSINATURA DO JOGO_MEDIEVAL.PY)
# ============================================================
def init_db():
    _ensure_local_file(USERS_LOCAL, DEFAULT_USERS)
    _ensure_local_file(ANALYTICS_LOCAL, DEFAULT_ANALYTICS)


def save_run(
    player_name: str,
    hero_class: str,
    result: str,
    floor_reached: int,
    hits_used: int,
    adjusted_hits: float,
    total_kills: int,
    gold_earned: int,
    relics_count: int,
):
    clean_name = (player_name or "Lutador Anônimo").strip()[:22] or "Lutador Anônimo"
    user_key = clean_name.lower()
    now_str = datetime.now().strftime("%d/%m/%Y %H:%M")
    adj = round(float(adjusted_hits), 2)
    is_win = result == "victory"

    # 1. Atualiza core/users.json (perfil + melhor run por classe)
    def mutate_users(doc: dict):
        users = doc.setdefault("users", {})
        profile = users.setdefault(
            user_key,
            {
                "display_name": clean_name,
                "total_runs": 0,
                "victories": 0,
                "total_kills": 0,
                "best_by_class": {},
                "last_played": now_str,
            },
        )
        profile["display_name"] = clean_name
        profile["total_runs"] += 1
        profile["total_kills"] += total_kills
        profile["last_played"] = now_str

        if is_win:
            profile["victories"] += 1
            best_map = profile.setdefault("best_by_class", {})
            prev = best_map.get(hero_class)
            is_better = (
                prev is None
                or adj < prev["adjusted_hits"]
                or (adj == prev["adjusted_hits"] and hits_used < prev["hits_used"])
            )
            if is_better:
                best_map[hero_class] = {
                    "hits_used": hits_used,
                    "adjusted_hits": adj,
                    "total_kills": total_kills,
                    "gold_earned": gold_earned,
                    "relics_count": relics_count,
                    "created_at": now_str,
                }

    # 2. Atualiza core/analytics.json (métricas globais + histórico)
    def mutate_analytics(doc: dict):
        summary = doc.setdefault("summary", json.loads(json.dumps(DEFAULT_ANALYTICS["summary"])))
        summary["total_runs"] += 1
        summary["all_kills"] += total_kills
        if is_win:
            summary["victories"] += 1
            if summary["best_score"] is None or adj < summary["best_score"]:
                summary["best_score"] = adj
            if summary["best_raw"] is None or hits_used < summary["best_raw"]:
                summary["best_raw"] = hits_used
        else:
            summary["defeats"] = summary.get("defeats", 0) + 1

        per_class = doc.setdefault("per_class", {})
        c_stat = per_class.setdefault(
            hero_class,
            {
                "hero_class": hero_class,
                "runs": 0,
                "wins": 0,
                "best_hits": None,
                "best_adj": None,
            },
        )
        c_stat["runs"] += 1
        if is_win:
            c_stat["wins"] += 1
            if c_stat["best_hits"] is None or hits_used < c_stat["best_hits"]:
                c_stat["best_hits"] = hits_used
            if c_stat["best_adj"] is None or adj < c_stat["best_adj"]:
                c_stat["best_adj"] = adj

        recent = doc.setdefault("recent_runs", [])
        recent.insert(
            0,
            {
                "player_name": clean_name,
                "hero_class": hero_class,
                "result": result,
                "floor_reached": floor_reached,
                "hits_used": hits_used,
                "adjusted_hits": adj,
                "total_kills": total_kills,
                "gold_earned": gold_earned,
                "relics_count": relics_count,
                "created_at": now_str,
            },
        )
        del recent[100:]  # Mantém as últimas 100 partidas no histórico

    _update_json("core/users.json", DEFAULT_USERS, mutate_users, f"ranking: update users ({clean_name})")
    _update_json("core/analytics.json", DEFAULT_ANALYTICS, mutate_analytics, f"analytics: record run ({clean_name})")


def get_ranking(class_filter: str = "Todas", limit: int = 10):
    doc = _load_json_cached("core/users.json")
    entries = []
    for profile in doc.get("users", {}).values():
        display_name = profile.get("display_name", "Lutador Anônimo")
        for hero_class, rec in profile.get("best_by_class", {}).items():
            if class_filter != "Todas" and hero_class != class_filter:
                continue
            entries.append(
                {
                    "player_name": display_name,
                    "hero_class": hero_class,
                    "hits_used": rec["hits_used"],
                    "adjusted_hits": rec["adjusted_hits"],
                    "total_kills": rec.get("total_kills", 0),
                    "relics_count": rec.get("relics_count", 0),
                    "created_at": rec.get("created_at", ""),
                }
            )
    entries.sort(key=lambda r: (r["adjusted_hits"], r["hits_used"]))
    return entries[:limit]


def get_global_stats():
    doc = _load_json_cached("core/analytics.json")
    summary = doc.get("summary", DEFAULT_ANALYTICS["summary"])
    per_class = doc.get("per_class", {})
    return summary, per_class
