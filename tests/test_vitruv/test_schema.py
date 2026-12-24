"""The published schema of the boundary table agrees with the reader on the form of each value.

Each case of `CASES` is a table that the schema and the reader `load_table` both accept, or both
reject. The reader validates the table against the schema, then checks four relations that the
schema cannot state: each dependency and each tool that knows an entity is a tool of the table,
each used format is owned by another tool, and no format has two owners. The cases of
`READER_ONLY` are tables that the schema accepts and the reader rejects for one of these relations.
"""

import json
from copy import deepcopy
from importlib.resources import files
from pathlib import Path
from typing import Any

import pytest
import yaml
from jsonschema import Draft202012Validator  # type: ignore[import-untyped]

from vitruv.boundaries import TableError, load_table

SCHEMA = json.loads(files("vitruv").joinpath("schemas/boundaries.v1.schema.json").read_text("utf-8"))
VALID: dict[str, Any] = {
    "_schema": "vitruv:boundaries@1",
    "defaults": {"folder": "tools", "exclude": ["docs/**"]},
    "tools": {
        "owner": {
            "path": "tools/owner",
            "names": ["owner", "the owner"],
            "packages": ["owner", "@owner/reader"],
            "interfaces": ["owner.api"],
            "formats": {
                "owner:record@1": {
                    "markers": ["owner:record@"],
                    "files": ["specs/record.schema.json"],
                }
            },
            "exclude": ["notes/**"],
            "include": ["src/**"],
        },
        "user": {
            "depends_on": ["owner"],
            "uses": {"owner:record@1": {"through": "owner.api"}},
        },
    },
    "entities": {"renderer": {"markers": ["viewer://"], "known_by": ["owner"]}},
}
DELETE = object()


def changed(*path: Any, value: Any) -> dict[str, Any]:
    """Return a copy of the valid table with the value at `path` replaced, or removed for
    `DELETE`."""
    data = deepcopy(VALID)
    *parents, last = path
    node: Any = data
    for key in parents:
        node = node[key]
    if value is DELETE:
        del node[last]
    else:
        node[last] = value
    return data


OWNER = ("tools", "owner")
FORMAT = (*OWNER, "formats", "owner:record@1")
USE = ("tools", "user", "uses", "owner:record@1")
ENTITY = ("entities", "renderer")
CASES = [
    ("valid", VALID, True),
    ("format and one tool", {"_schema": "vitruv:boundaries@1", "tools": {"lone": {}}}, True),
    ("no defaults", changed("defaults", value=DELETE), True),
    ("no entities", changed("entities", value=DELETE), True),
    ("empty defaults", changed("defaults", value={}), True),
    ("name with digits and dashes", changed("tools", "tool-2b", value={}), True),
    # Format and top level
    ("absent format", changed("_schema", value=DELETE), False),
    ("other format", changed("_schema", value="vitruv:boundaries@2"), False),
    ("unknown top key", changed("extra", value=1), False),
    ("absent tools", changed("tools", value=DELETE), False),
    ("no tool", changed("tools", value={}), False),
    ("tools as array", changed("tools", value=["owner"]), False),
    # Defaults
    ("unknown defaults key", changed("defaults", "extra", value=1), False),
    ("absolute default folder", changed("defaults", "folder", value="/tools"), False),
    ("default folder with parent segment", changed("defaults", "folder", value="a/../b"), False),
    ("empty default folder", changed("defaults", "folder", value=""), False),
    ("default folder as number", changed("defaults", "folder", value=1), False),
    ("default exclusions as string", changed("defaults", "exclude", value="docs/**"), False),
    ("repeated default exclusion", changed("defaults", "exclude", value=["a", "a"]), False),
    ("empty default exclusion", changed("defaults", "exclude", value=[""]), False),
    # Names of tools and entities
    ("tool name with capital", changed("tools", "Tool", value={}), False),
    ("tool name with underscore", changed("tools", "a_b", value={}), False),
    ("tool name with double dash", changed("tools", "a--b", value={}), False),
    ("tool name that starts with a digit", changed("tools", "2b", value={}), False),
    ("tool as null", changed("tools", "lone", value=None), False),
    ("tool as string", changed("tools", "lone", value="tools/lone"), False),
    (
        "entity name with capital",
        changed("entities", "Renderer", value={"markers": ["abc"]}),
        False,
    ),
    # Tool
    ("unknown tool key", changed(*OWNER, "extra", value=1), False),
    ("absolute tool path", changed(*OWNER, "path", value="/tools/owner"), False),
    ("tool path with parent segment", changed(*OWNER, "path", value="../owner"), False),
    ("no tool word", changed(*OWNER, "names", value=[]), False),
    ("short tool word", changed(*OWNER, "names", value=["ow"]), False),
    ("repeated tool word", changed(*OWNER, "names", value=["owner", "owner"]), False),
    ("tool words as string", changed(*OWNER, "names", value="owner"), False),
    ("dependency with capital", changed("tools", "user", "depends_on", value=["Owner"]), False),
    (
        "repeated dependency",
        changed("tools", "user", "depends_on", value=["owner", "owner"]),
        False,
    ),
    ("no package", changed(*OWNER, "packages", value=[]), True),
    ("empty package", changed(*OWNER, "packages", value=[""]), False),
    ("repeated package", changed(*OWNER, "packages", value=["owner", "owner"]), False),
    ("empty interface", changed(*OWNER, "interfaces", value=[""]), False),
    ("repeated interface", changed(*OWNER, "interfaces", value=["a", "a"]), False),
    ("interface as number", changed(*OWNER, "interfaces", value=[1]), False),
    ("repeated exclusion", changed(*OWNER, "exclude", value=["a", "a"]), False),
    ("empty inclusion", changed(*OWNER, "include", value=[""]), False),
    ("inclusions as string", changed(*OWNER, "include", value="src/**"), False),
    # Owned formats
    ("formats as array", changed(*OWNER, "formats", value=["owner:record@1"]), False),
    ("unknown format key", changed(*FORMAT, "extra", value=1), False),
    ("format without marker", changed(*FORMAT, "markers", value=[]), False),
    ("short format marker", changed(*FORMAT, "markers", value=["ab"]), False),
    ("repeated format marker", changed(*FORMAT, "markers", value=["abc", "abc"]), False),
    ("absolute published file", changed(*FORMAT, "files", value=["/specs/a.json"]), False),
    ("repeated published file", changed(*FORMAT, "files", value=["a.json", "a.json"]), False),
    ("format without markers or files", changed(*FORMAT, value={}), True),
    # Used formats
    ("use without implementation", changed(*USE, value={}), False),
    ("empty implementation", changed(*USE, "through", value=""), False),
    ("implementation as number", changed(*USE, "through", value=1), False),
    ("unknown use key", changed(*USE, "extra", value=1), False),
    # Entities
    ("entities as array", changed("entities", value=["renderer"]), False),
    ("entity without markers", changed(*ENTITY, "markers", value=DELETE), False),
    ("short entity marker", changed(*ENTITY, "markers", value=["ab"]), False),
    ("unknown entity key", changed(*ENTITY, "extra", value=1), False),
    ("knower with capital", changed(*ENTITY, "known_by", value=["Owner"]), False),
    ("repeated knower", changed(*ENTITY, "known_by", value=["owner", "owner"]), False),
]
READER_ONLY = [
    ("unknown dependency", changed("tools", "user", "depends_on", value=["ghost"])),
    ("unknown knower", changed(*ENTITY, "known_by", value=["ghost"])),
    ("format owned by none", changed("tools", "user", "uses", value={"x:y@1": {"through": "x"}})),
    (
        "format used by its owner",
        changed(*OWNER, "uses", value={"owner:record@1": {"through": "o"}}),
    ),
    ("format of two owners", changed("tools", "user", "formats", value={"owner:record@1": {}})),
]


def reader_accepts(root: Path, data: dict[str, Any]) -> bool:
    """Return whether `load_table` accepts `data`, written as a YAML file below `root`."""
    path = root / "boundaries.yml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    try:
        load_table(path)
    except TableError:
        return False
    return True


@pytest.mark.parametrize(
    ("data", "accepted"), [case[1:] for case in CASES], ids=[case[0] for case in CASES]
)
def test_schema_and_reader_agree(tmp_path: Path, data: dict[str, Any], accepted: bool) -> None:
    schema = Draft202012Validator(SCHEMA).is_valid(data)
    assert (schema, reader_accepts(tmp_path, data)) == (accepted, accepted)


@pytest.mark.parametrize("data", [case[1] for case in READER_ONLY], ids=[c[0] for c in READER_ONLY])
def test_reader_alone_rejects(tmp_path: Path, data: dict[str, Any]) -> None:
    assert Draft202012Validator(SCHEMA).is_valid(data)
    assert not reader_accepts(tmp_path, data)


def test_schema_is_valid() -> None:
    Draft202012Validator.check_schema(SCHEMA)
