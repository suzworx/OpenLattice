"""Regression test for the visual business-experience example."""

from pathlib import Path

from openlattice.parser import parse_file

REPO_ROOT = Path(__file__).resolve().parent.parent
SPEC_FILE = REPO_ROOT / "examples" / "action-inbox" / "action-inbox.lattice"


def test_action_inbox_spec_parses_and_links_agent_tools():
    spec = parse_file(str(SPEC_FILE))

    assert [entity.name for entity in spec.entities] == ["Inquiry"]
    assert [api.name for api in spec.apis] == ["ListInquiries", "ApproveReply"]
    assert spec.apis[1].publishes == ["ReplyApproved"]
    assert spec.events[0].published_by == ["ApproveReply"]

    agent = spec.agents[0]
    assert agent.name == "ReplyDrafter"
    assert agent.output_type == "Inquiry"
    assert agent.tools == ["ListInquiries"]
