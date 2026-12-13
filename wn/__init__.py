"""
Wordnet Interface.
"""

__all__ = (
    "ConfigurationError",
    "Count",
    "DatabaseError",
    "Definition",
    "Error",
    "Example",
    "Form",
    "Lexicon",
    "ProjectError",
    "Pronunciation",
    "Relation",
    "Sense",
    "Synset",
    "Tag",
    "WnWarning",
    "Word",
    "Wordnet",
    "__version__",
    "add",
    "add_lexical_resource",
    "download",
    "export",
    "lemmas",
    "lexicons",
    "projects",
    "remove",
    "reset_database",
    "sense",
    "senses",
    "synset",
    "synsets",
    "word",
    "words",
)
__version__ = "1.1.1"

from typing import TYPE_CHECKING

from wn._config import config  # noqa: F401
from wn._core import (
    Count,
    Definition,
    Example,
    Form,
    Pronunciation,
    Relation,
    Sense,
    Synset,
    Tag,
    Word,
)
from wn._exceptions import (
    ConfigurationError,
    DatabaseError,
    Error,
    ProjectError,
    WnWarning,
)
from wn._lexicon import Lexicon
from wn._module_functions import (
    lemmas,
    lexicons,
    projects,
    reset_database,
    sense,
    senses,
    synset,
    synsets,
    word,
    words,
)
from wn._wordnet import Wordnet

if TYPE_CHECKING:
    from wn._add import add, add_lexical_resource, remove
    from wn._download import download
    from wn._export import export

_LAZY = {
    "add": "wn._add",
    "add_lexical_resource": "wn._add",
    "remove": "wn._add",
    "download": "wn._download",
    "export": "wn._export",
}


def __getattr__(name: str):
    if name in _LAZY:
        import importlib

        value = getattr(importlib.import_module(_LAZY[name]), name)
        globals()[name] = value
        return value
    raise AttributeError(f"module 'wn' has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
