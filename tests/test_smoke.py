from pathlib import Path

def test_project_structure_exists():
    assert Path("mappings/mitre_atlas/sample_mapping.json").exists()
    assert Path("policies/compliance/baseline_policy.json").exists()
    assert Path("evals/sample_probes.jsonl").exists()
