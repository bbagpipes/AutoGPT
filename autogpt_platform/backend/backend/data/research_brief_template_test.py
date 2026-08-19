import json
from pathlib import Path

TEMPLATE_PATH = (
    Path(__file__).parents[3]
    / "graph_templates"
    / "Personal Research Brief_v1.json"
)


def test_research_brief_requires_human_approval_before_output():
    graph = json.loads(TEMPLATE_PATH.read_text())
    nodes = {node["id"]: node for node in graph["nodes"]}
    links = graph["links"]

    research_nodes = {
        node_id
        for node_id, node in nodes.items()
        if node["block_id"] == "c8a5f2e9-8b3d-4a7e-9f6c-1d5e3c9b7a4f"
    }
    review_nodes = {
        node_id
        for node_id, node in nodes.items()
        if node["block_id"] == "8b2a7b3c-6e9d-4a5f-8c1b-2e3f4a5b6c7d"
    }
    output_nodes = {
        node_id
        for node_id, node in nodes.items()
        if node["block_id"] == "363ae599-353e-4804-937e-b2ee3cef3da4"
    }

    assert len(research_nodes) == len(review_nodes) == len(output_nodes) == 1
    research_id = research_nodes.pop()
    review_id = review_nodes.pop()
    output_id = output_nodes.pop()
    assert any(
        link["source_id"] == research_id
        and link["sink_id"] == review_id
        and link["source_name"] == "response"
        and link["sink_name"] == "data"
        for link in links
    )
    assert any(
        link["source_id"] == review_id
        and link["sink_id"] == output_id
        and link["source_name"] == "approved_data"
        and link["sink_name"] == "value"
        for link in links
    )
    assert not any(
        link["source_id"] == research_id and link["sink_id"] == output_id
        for link in links
    )
