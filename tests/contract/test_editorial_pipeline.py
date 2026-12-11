from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from tests.support.contracts import require_target, trace_message

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.trace("EDITORIAL-KISS-001")
@pytest.mark.red_expected
def test_only_one_native_editorial_schedule_is_enabled() -> None:
    schedules = sorted(path.name for path in (ROOT / ".automation/schedules").glob("*.json"))
    assert schedules == ["editorial.json"], trace_message(
        "EDITORIAL-KISS-001", f"expected one schedule, found {schedules}"
    )

    descriptor = json.loads(
        require_target(".automation/schedules/editorial.json", "EDITORIAL-KISS-001").read_text(
            encoding="utf-8"
        )
    )
    assert descriptor["automation_id"] == "mr-agentes-noticias"
    assert descriptor["name"] == "MR Agentes — Editorial diario"
    assert descriptor["status"] == "active" and descriptor["registered"] is True
    assert descriptor["timezone"] == "America/Cordoba"
    assert descriptor["weekdays"] == [0, 1, 2, 3, 4, 5, 6]
    assert descriptor["local_times"] == ["05:00"]
    assert descriptor["cron"] == "0 5 * * *"
    assert "retry" not in descriptor
    assert descriptor["conversation"] == "new"
    assert descriptor["workspace"] == "self_managed_worktree"
    assert descriptor["model"] == "gpt-6-luna"
    assert descriptor["reasoning_effort"] == "xhigh"
    assert descriptor["skill"] == "mragentes-editorial-publisher"
    assert descriptor["branch_template"] == "automation/editorial/{date}"
    assert descriptor["notification_policy"] == "default"
    assert descriptor["output"] == {
        "notes_per_run": 1,
        "facebook_posts_per_note": 1,
        "instagram_posts_per_note": 1,
    }


@pytest.mark.trace("EDITORIAL-KISS-002")
@pytest.mark.red_expected
def test_one_skill_owns_the_complete_local_editorial_transaction() -> None:
    skill_dirs = sorted(path.name for path in (ROOT / ".agents/skills").iterdir() if path.is_dir())
    assert skill_dirs == ["mragentes-editorial-publisher"], trace_message(
        "EDITORIAL-KISS-002", f"expected one skill, found {skill_dirs}"
    )
    source = require_target(
        ".agents/skills/mragentes-editorial-publisher/SKILL.md", "EDITORIAL-KISS-002"
    ).read_text(encoding="utf-8")
    for term in (
        "name: mragentes-editorial-publisher",
        "05:00",
        "una nota",
        "Facebook",
        "Instagram",
        "JSON",
        "needs_review",
        "editorial_release.py",
    ):
        assert term.casefold() in source.casefold(), trace_message(
            "EDITORIAL-KISS-002", f"editorial skill lacks {term!r}"
        )


@pytest.mark.trace("EDITORIAL-KISS-003")
@pytest.mark.red_expected
def test_deploy_owns_both_post_publication_effects_without_dispatch_chains() -> None:
    obsolete = {
        "notify-note.yml",
        "social-daily.yml",
        "social-note.yml",
        "social.yml",
    }
    workflows = {path.name for path in (ROOT / ".github/workflows").glob("*.yml")}
    assert workflows.isdisjoint(obsolete), trace_message(
        "EDITORIAL-KISS-003", f"obsolete workflows remain: {sorted(workflows & obsolete)}"
    )

    path = require_target(".github/workflows/deploy.yml", "EDITORIAL-KISS-003")
    source = path.read_text(encoding="utf-8")
    parsed = yaml.safe_load(source)
    jobs = parsed["jobs"]
    assert {"wait_for_publication", "publish_meta", "notify_push"} <= set(jobs)
    assert jobs["publish_meta"]["needs"] == ["wait_for_publication", "build"]
    assert jobs["notify_push"]["needs"] == ["wait_for_publication", "build"]
    assert jobs["publish_meta"]["environment"] == "meta-testing"
    assert jobs["notify_push"]["environment"] == "cloudflare-production"
    assert "scripts.social deliver-note" in source
    assert "scripts.notifications.notify_deployed_note" in source
    assert "gh workflow run" not in source
    assert "daily_drafts" not in source


@pytest.mark.trace("EDITORIAL-KISS-004")
@pytest.mark.red_expected
def test_only_editorial_branches_enter_the_automation_gate() -> None:
    intake = require_target(
        ".github/workflows/automation-intake.yml", "EDITORIAL-KISS-004"
    ).read_text(encoding="utf-8")
    assert "startsWith(github.event.workflow_run.head_branch, 'automation/editorial/')" in intake
    for obsolete in (
        "automation/news/**",
        "automation/blog/**",
        "automation/social/**",
        "automation/recovery/**",
    ):
        assert obsolete not in intake


@pytest.mark.trace("EDITORIAL-KISS-005")
@pytest.mark.red_expected
def test_release_script_uses_temporary_worktree_and_gh_authentication() -> None:
    contract = json.loads(
        require_target(".automation/github/editorial-egress.json", "EDITORIAL-KISS-005").read_text(
            encoding="utf-8"
        )
    )
    assert contract["workspace"]["mode"] == "temporary_worktree"
    assert contract["workspace"]["base_ref"] == "origin/main"
    assert contract["authentication"]["method"] == "gh_os_keyring"
    assert contract["delivery"]["paths"] == 6
