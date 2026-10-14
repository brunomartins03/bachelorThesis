"""Graph factories for ``langgraph dev`` / LangGraph Studio (see ``langgraph.json``).

Settings come from the YAML file named by ``AF_CONFIG`` (optional) and ``AF_*`` env vars.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from langgraph.graph.state import CompiledStateGraph

from autoformalizer.api import make_deps
from autoformalizer.config import load_settings
from autoformalizer.graph.document import build_document_graph
from autoformalizer.graph.state import Deps
from autoformalizer.graph.unit import build_unit_graph


def _deps() -> Deps:
    config = os.environ.get("AF_CONFIG")
    return make_deps(load_settings(Path(config) if config else None))


def document_graph() -> CompiledStateGraph[Any, Any, Any, Any]:
    return build_document_graph(_deps())


def unit_graph() -> CompiledStateGraph[Any, Any, Any, Any]:
    return build_unit_graph(_deps())
