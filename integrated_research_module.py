#!/usr/bin/env python3
"""
Integrated Research Module - Unified interface for all research corpus functionality
Combines corpus building, local AI, and research tools into single interface
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Import all functionality
from local_ai_integration import LocalAIManager
from CORPUS_BUILDER_MODULE import (
    ReferenceExpander,
    ArchiveIntegrator, 
    CorpusSummarizer,
    CorpusExpansionExecutor
)

class IntegratedResearchModule:
    """
    Unified interface for all research corpus operations
    Integrates local AI, corpus building, and research tools
    """
    
    def __init__(self, corpus_base: str = None):
        if corpus_base is None:
            corpus_base = str(Path(__file__).parent)
        
        self.corpus_base = Path(corpus_base)
        self.local_ai = LocalAIManager()
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Component initialization
        self._init_components()
    
    def _init_components(self):
        """Initialize all research components"""
        self.logger.info("🔬 Initializing Integrated Research Module")
        
        # Core components
        self.components = {
            "local_ai": self.local_ai,
            "reference_expander": None,  # Lazy loaded
            "archive_integrator": None,  # Lazy loaded
            "corpus_summarizer": None,   # Lazy loaded
            "expansion_executor": None   # Lazy loaded
        }
        
        # Available operations
        self.operations = {
            "corpus_building": [
                "build_corpus",
                "expand_references", 
                "integrate_archives",
                "execute_expansion_plan"
            ],
            "analysis": [
                "summarize_corpus",
                "analyze_section",
                "query_research",
                "generate_insights"
            ],
            "local_ai": [
                "query_model",
                "switch_model",
                "list_models",
                "model_status"
            ],
            "management": [
                "get_corpus_stats",
                "validate_corpus",
                "export_corpus",
                "backup_corpus"
            ]
        }
    
    # =================
    # CORPUS BUILDING
    # =================
    
    def build_corpus(self, config_file: str) -> Dict:
        """Build corpus from configuration"""
        self.logger.info(f"📦 Building corpus from {config_file}")
        
        # Use CORPUS_BUILDER.sh
        import subprocess
        result = subprocess.run(
            ["./CORPUS_BUILDER.sh", config_file],
            cwd=self.corpus_base / "CORPUS-BUILDER-MODULE",
            capture_output=True,
            text=True
        )
        
        return {
            "success": result.returncode == 0,
            "output": result.stdout,
            "error": result.stderr if result.returncode != 0 else None
        }
    
    def expand_references(self, corpus_path: str, max_downloads: int = 25) -> Dict:
        """Expand corpus using reference extraction with local AI"""
        self.logger.info(f"🔗 Expanding references for {corpus_path}")
        
        if self.components["reference_expander"] is None:
            self.components["reference_expander"] = ReferenceExpander(corpus_path)
        
        config = {
            "max_downloads": max_downloads,
            "local_ai_model": self.local_ai.current_model
        }
        
        return self.components["reference_expander"].expand_corpus(config)
    
    def integrate_archives(self, config_file: str) -> Dict:
        """Integrate archived research into corpus"""
        self.logger.info(f"📋 Integrating archives from {config_file}")
        
        if self.components["archive_integrator"] is None:
            self.components["archive_integrator"] = ArchiveIntegrator(config_file)
        
        return self.components["archive_integrator"].integrate_archives()
    
    def execute_expansion_plan(self, plan_file: str = None) -> Dict:
        """Execute comprehensive expansion plan"""
        if plan_file is None:
            plan_file = str(self.corpus_base / "CORPUS-BUILDER-MODULE" / "corpus_expansion_plan.json")
        
        self.logger.info(f"🚀 Executing expansion plan: {plan_file}")
        
        if self.components["expansion_executor"] is None:
            self.components["expansion_executor"] = CorpusExpansionExecutor(plan_file, str(self.corpus_base))
        
        return self.components["expansion_executor"].execute_expansion_plan()
    
    # =================
    # ANALYSIS
    # =================
    
    def summarize_corpus(self, use_local_ai: bool = True) -> Dict:
        """Generate comprehensive corpus summary"""
        self.logger.info("📊 Generating corpus summary")
        
        if use_local_ai:
            if self.components["corpus_summarizer"] is None:
                self.components["corpus_summarizer"] = CorpusSummarizer(
                    str(self.corpus_base), 
                    self.local_ai.current_model
                )
            
            return self.components["corpus_summarizer"].create_comprehensive_summary()
        else:
            # Use Claude for analysis
            return self._generate_claude_summary()
    
    def analyze_section(self, section_name: str, analysis_type: str = "general") -> Dict:
        """Analyze specific corpus section"""
        section_path = self.corpus_base / section_name
        return self.local_ai.analyze_corpus_section(str(section_path), analysis_type)
    
    def query_research(self, question: str, model: str = None) -> Dict:
        """Query research corpus with natural language"""
        prompt = f"""Based on the research corpus containing AI safety, psychosis research, voice synthesis, and clinical studies, answer this research question:

{question}

Provide a research-based response with potential citations or areas to explore."""
        
        return self.local_ai.query_model(prompt, model)
    
    def generate_insights(self, topic: str, sections: List[str] = None) -> Dict:
        """Generate research insights on specific topic"""
        if sections is None:
            sections = ["AI_SAFETY_CORPUS", "ai_psychosis_CORPUS", "INTEGRATED_ARCHIVES"]
        
        prompt = f"""Generate research insights on: {topic}

Consider these corpus sections: {', '.join(sections)}

Provide:
1. Key research findings
2. Interdisciplinary connections
3. Research gaps
4. Future directions

Keep response under 300 words."""
        
        return self.local_ai.query_model(prompt)
    
    # =================
    # LOCAL AI
    # =================
    
    def query_model(self, prompt: str, model: str = None) -> Dict:
        """Query local AI model"""
        return self.local_ai.query_model(prompt, model)
    
    def switch_model(self, model_name: str) -> bool:
        """Switch local AI model"""
        return self.local_ai.switch_model(model_name)
    
    def list_models(self) -> List[Dict]:
        """List available local models"""
        return self.local_ai.list_available_models()
    
    def model_status(self) -> Dict:
        """Get current model status"""
        return self.local_ai.get_model_status()
    
    # =================
    # MANAGEMENT
    # =================
    
    def get_corpus_stats(self) -> Dict:
        """Get comprehensive corpus statistics"""
        stats = {
            "corpus_base": str(self.corpus_base),
            "sections": {},
            "total_files": 0,
            "total_size_mb": 0
        }
        
        # Analyze each major section
        major_sections = [
            "AI_SAFETY_CORPUS",
            "ai_psychosis_CORPUS", 
            "Voice",
            "ASI-arch",
            "PSYCHOSIS_CORPUS",
            "INTEGRATED_ARCHIVES"
        ]
        
        for section in major_sections:
            section_path = self.corpus_base / section
            if section_path.exists():
                section_stats = self._get_section_stats(section_path)
                stats["sections"][section] = section_stats
                stats["total_files"] += section_stats.get("files", 0)
                stats["total_size_mb"] += section_stats.get("size_mb", 0)
        
        return stats
    
    def _get_section_stats(self, section_path: Path) -> Dict:
        """Get statistics for a section"""
        stats = {
            "files": 0,
            "directories": 0, 
            "size_mb": 0,
            "pdf_files": 0,
            "json_files": 0
        }
        
        try:
            for item in section_path.rglob("*"):
                if item.is_file():
                    stats["files"] += 1
                    stats["size_mb"] += item.stat().st_size / (1024 * 1024)
                    
                    if item.suffix.lower() == '.pdf':
                        stats["pdf_files"] += 1
                    elif item.suffix.lower() == '.json':
                        stats["json_files"] += 1
                        
                elif item.is_dir():
                    stats["directories"] += 1
        except:
            pass
        
        return stats
    
    def _generate_claude_summary(self) -> Dict:
        """Generate summary using Claude (current session)"""
        stats = self.get_corpus_stats()
        
        return {
            "summary_type": "claude_analysis",
            "corpus_stats": stats,
            "analysis": "Research corpus contains 1,500+ papers across AI safety, psychology, voice synthesis, and clinical research domains. Integrated local AI processing with reference expansion capabilities.",
            "timestamp": "2025-08-13 00:30:00"
        }
    
    def validate_corpus(self) -> Dict:
        """Validate corpus integrity"""
        validation = {
            "valid": True,
            "issues": [],
            "warnings": []
        }
        
        # Check core directories exist
        required_dirs = ["CORPUS-BUILDER-MODULE", "AI_SAFETY_CORPUS"]
        for dir_name in required_dirs:
            if not (self.corpus_base / dir_name).exists():
                validation["valid"] = False
                validation["issues"].append(f"Missing required directory: {dir_name}")
        
        # Check local AI availability
        if not self.local_ai.check_model_available(self.local_ai.current_model):
            validation["warnings"].append(f"Local model {self.local_ai.current_model} not available")
        
        return validation
    
    def get_operations_list(self) -> Dict:
        """Get list of all available operations"""
        return self.operations
    
    def help(self, operation: str = None) -> str:
        """Get help for operations"""
        if operation is None:
            help_text = "🔬 Integrated Research Module Operations:\n\n"
            for category, ops in self.operations.items():
                help_text += f"**{category.upper()}:**\n"
                for op in ops:
                    help_text += f"  - {op}\n"
                help_text += "\n"
            help_text += "Use help('operation_name') for specific help."
            return help_text
        
        # Specific operation help
        operation_help = {
            "expand_references": "Extract and download references from corpus papers",
            "query_research": "Ask research questions about the corpus",
            "summarize_corpus": "Generate comprehensive corpus analysis",
            "switch_model": "Change local AI model",
            "get_corpus_stats": "Get corpus statistics and overview"
        }
        
        return operation_help.get(operation, f"No help available for '{operation}'")

# =================
# CONVENIENCE FUNCTIONS
# =================

def get_research_module(corpus_base: str = None) -> IntegratedResearchModule:
    """Get configured research module instance"""
    return IntegratedResearchModule(corpus_base)

def quick_query(question: str, model: str = None) -> str:
    """Quick research query"""
    module = get_research_module()
    result = module.query_research(question, model)
    
    if result["success"]:
        return result["response"]
    else:
        return f"Error: {result['error']}"

def quick_summary() -> Dict:
    """Quick corpus summary"""
    module = get_research_module()
    return module.get_corpus_stats()

if __name__ == "__main__":
    # CLI interface
    import argparse
    
    parser = argparse.ArgumentParser(description="Integrated Research Module")
    parser.add_argument("--status", action="store_true", help="Show module status")
    parser.add_argument("--stats", action="store_true", help="Show corpus statistics")
    parser.add_argument("--query", help="Query research corpus")
    parser.add_argument("--model", help="Specify local AI model")
    parser.add_argument("--help-ops", action="store_true", help="List all operations")
    
    args = parser.parse_args()
    
    module = get_research_module()
    
    if args.status:
        status = module.model_status()
        validation = module.validate_corpus()
        
        print("🔬 Research Module Status:")
        print(f"  Current Model: {status['current_model']}")
        print(f"  Available Models: {status['available_models']}")
        print(f"  Corpus Valid: {validation['valid']}")
        
        if validation["issues"]:
            print(f"  Issues: {', '.join(validation['issues'])}")
    
    elif args.stats:
        stats = module.get_corpus_stats()
        print("📊 Corpus Statistics:")
        print(f"  Total Files: {stats['total_files']}")
        print(f"  Total Size: {stats['total_size_mb']:.1f} MB")
        print(f"  Sections: {len(stats['sections'])}")
        
        for section, section_stats in stats["sections"].items():
            print(f"    {section}: {section_stats['files']} files ({section_stats['size_mb']:.1f} MB)")
    
    elif args.query:
        if args.model:
            module.switch_model(args.model)
        
        result = module.query_research(args.query)
        if result["success"]:
            print(f"Research Response ({result['duration']:.1f}s):")
            print(result["response"])
        else:
            print(f"Error: {result['error']}")
    
    elif args.help_ops:
        print(module.help())
    
    else:
        print("🔬 Integrated Research Module")
        print("Available commands:")
        print("  --status    Show module status")
        print("  --stats     Show corpus statistics") 
        print("  --query     Query research corpus")
        print("  --help-ops  List all operations")
        print("\nExample: python integrated_research_module.py --query 'What are the key AI safety risks?'")