from pathlib import Path

def project_path(*parts):
    return Path(__file__).resolve().parent.joinpath(*parts)
