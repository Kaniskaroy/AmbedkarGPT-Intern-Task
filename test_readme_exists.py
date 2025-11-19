import pathlib
def test_readme_present():
    assert pathlib.Path("README.md").exists()
