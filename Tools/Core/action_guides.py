"""Fixed, Studio-relative guides selected from structured workflow state."""
from pathlib import Path

STUDIO_ROOT = Path(__file__).resolve().parents[2]
WORKER_COMMUNICATION_GUIDE = "Workflows/AllWorker/Worker-Communication.md"
STANDALONE_WORKER_COMMUNICATION_GUIDE = "Workflows/AllWorker/Standalone-Worker-Communication.md"
ORCHESTRATOR_GUIDES = {
    "DISPATCH": "Tools/ActionGuide/Orchestrator/Dispatch.md",
    "HANDLE_EVENT": "Tools/ActionGuide/Orchestrator/HandleEvent.md",
    "ACCEPT_PLAN": "Tools/ActionGuide/Orchestrator/AcceptPlan.md",
    "ACCEPT_TICKET": "Tools/ActionGuide/Orchestrator/AcceptTicket.md",
    "SCHEDULE_REVISION": "Tools/ActionGuide/Orchestrator/ScheduleRevision.md",
    "ASK_OWNER": "Tools/ActionGuide/Orchestrator/AskOwner.md",
    "WAIT": "Tools/ActionGuide/Orchestrator/Wait.md",
    "END_TURN": "Tools/ActionGuide/Orchestrator/EndTurn.md",
    "RECONCILE": "Tools/ActionGuide/Orchestrator/Reconcile.md",
    "MERGE": "Tools/ActionGuide/Orchestrator/Merge.md",
    "COMPLETE": "Tools/ActionGuide/Orchestrator/Complete.md",
    "STOP": "Tools/ActionGuide/Orchestrator/Stop.md",
}
PM_GUIDES = {
    "intake": "Tools/ActionGuide/Project-Manager/Intake.md",
    "reconciliation": "Tools/ActionGuide/Project-Manager/Reconciliation.md",
}


def checked_path(path):
    if not (STUDIO_ROOT / path).is_file():
        raise ValueError("Missing action guide: " + path)
    return path


def action_guide(action):
    return checked_path(ORCHESTRATOR_GUIDES[action])


def assignment_guide(assignment):
    if assignment["role"] != "production.project-manager":
        return None
    key = "intake" if assignment["id"] == "PM-INITIAL" else "reconciliation"
    return checked_path(PM_GUIDES[key])


def worker_communication_guide():
    return checked_path(WORKER_COMMUNICATION_GUIDE)


def guides_for_role(role_name):
    """Dependency discovery uses the same paths as the runtime."""
    if role_name == "Orchestrator":
        return tuple(ORCHESTRATOR_GUIDES.values())
    worker_guides = (WORKER_COMMUNICATION_GUIDE, STANDALONE_WORKER_COMMUNICATION_GUIDE)
    if role_name == "Project-Manager":
        return tuple(PM_GUIDES.values()) + worker_guides
    return worker_guides
