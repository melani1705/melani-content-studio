"""Validate a project and produce a reproducible local production manifest."""
from hashlib import sha256
import json

class PlanError(Exception):
    """Invalid or incomplete project."""

def require(condition, message):
    if not condition:
        raise PlanError(message)

def build_plan(project):
    require(isinstance(project, dict), "Project must be a JSON object")
    require(isinstance(project.get("title"), str) and bool(project["title"].strip()), "Title required")
    characters = project.get("characters")
    assets = project.get("assets")
    scenes = project.get("scenes")
    require(isinstance(characters, list), "Characters must be a list")
    require(isinstance(assets, list), "Assets must be a list")
    require(isinstance(scenes, list) and bool(scenes), "At least one scene is required")
    def index(items, label):
        result = {}
        for item in items:
            require(isinstance(item, dict), f"Invalid {label}")
            ident = item.get("id")
            require(isinstance(ident, str) and bool(ident.strip()) and ident not in result,
                    f"Missing or duplicate {label} ID: {ident}")
            result[ident] = item
        return result
    char_index = index(characters, "character")
    asset_index = index(assets, "asset")
    index(scenes, "scene")
    for asset in assets:
        require(asset.get("rights") in {"original", "user_owned", "licensed", "public_domain"},
                f"Rights not established for asset {asset['id']}")
        require(isinstance(asset.get("source"), str) and bool(asset["source"].strip()),
                f"Missing source for asset {asset['id']}")
    for ch in characters:
        refs = ch.get("asset_ids", [])
        require(isinstance(refs, list) and all(isinstance(i, str) and i in asset_index for i in refs),
                f"Invalid character references: {ch['id']}")
        require(isinstance(ch.get("identity"), str) and bool(ch["identity"].strip()),
                f"Missing identity for {ch['id']}")
    timeline, current = [], 0
    for scene in scenes:
        seconds = scene.get("seconds")
        require(isinstance(seconds, (float, int)) and not isinstance(seconds, bool)
                and 0 < seconds <= 60, f"Invalid duration for {scene['id']}")
        for field in ("action", "camera", "caption"):
            require(isinstance(scene.get(field), str), f"Missing {field} for {scene['id']}")
        ids = scene.get("character_ids", [])
        require(isinstance(ids, list) and all(isinstance(i, str) and i in char_index for i in ids),
                f"Unknown character for {scene['id']}")
        scene_assets = scene.get("asset_ids", [])
        require(isinstance(scene_assets, list) and all(isinstance(i, str) and i in asset_index for i in scene_assets),
                f"Unknown asset for {scene['id']}")
        timeline.append({"id": scene["id"], "start_seconds": round(current, 4),
                         "end_seconds": round(current + seconds, 4),
                         "action": scene["action"], "camera": scene["camera"],
                         "caption": scene["caption"], "character_ids": ids,
                         "asset_ids": scene_assets, "status": "planned",
                         "render": None})
        current += seconds
    digest = sha256(json.dumps(project, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return {"schema_version": 1, "project_title": project["title"], "project_sha256": digest,
            "status": "planned", "output_profile": {"width": 1080, "height": 1920,
            "duration_seconds": round(current, 4)}, "characters": characters,
            "assets": assets, "timeline": timeline, "provider": None,
            "render": {"enabled": False, "reason": "Provider not connected"},
            "publication": {"enabled": False, "approval": None, "remote_id": None},
            "analytics": {"enabled": False}, "next": "Review storyboard, then approve provider setup"}
