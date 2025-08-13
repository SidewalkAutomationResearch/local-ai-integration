#!/usr/bin/env python3
"""
Local AI Integration Module - Unified local LLM interface
Self-contained module for local AI operations with Ollama
"""

from .local_ai_integration import (
    LocalAIManager,
    get_local_ai_manager,
    query_local_ai,
    list_local_models
)

from .integrated_research_module import (
    IntegratedResearchModule,
    get_research_module,
    quick_query,
    quick_summary
)

__version__ = "1.0.0"
__author__ = "DFA_SUITE Research Team"

# Core functionality exports
__all__ = [
    "LocalAIManager",
    "IntegratedResearchModule",
    "get_local_ai_manager",
    "get_research_module", 
    "query_local_ai",
    "list_local_models",
    "quick_query",
    "quick_summary"
]

# Convenience functions for quick access
def setup_local_ai(model: str = "qwen-research") -> LocalAIManager:
    """Setup and configure local AI manager"""
    manager = LocalAIManager()
    if manager.check_model_available(model):
        manager.switch_model(model)
    return manager

def setup_research_module(corpus_base: str = None) -> IntegratedResearchModule:
    """Setup integrated research module with local AI"""
    return IntegratedResearchModule(corpus_base)

# Module configuration
DEFAULT_CONFIG = {
    "local_ai_mode": True,
    "model": "qwen-research",
    "local_download_model": "qwen-research",
    "analysis_focus": "comprehensive_research_analysis"
}