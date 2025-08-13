#!/usr/bin/env python3
"""
Local AI Integration Module - Unified local LLM interface
Integrates all local AI functionality for research corpus operations
"""

import json
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging

class LocalAIManager:
    """Unified interface for local AI operations"""
    
    def __init__(self, config_file: str = None):
        self.config = self._load_config(config_file)
        self.current_model = self.config.get("local_download_model", "qwen-research")
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Available models and their capabilities
        self.model_capabilities = {
            "qwen-research": {
                "tasks": ["research", "analysis", "corpus_processing", "expansion"],
                "size": "4.7GB",
                "speed": "fast",
                "context": "8192"
            },
            "qwen2.5-coder:7b": {
                "tasks": ["coding", "development", "technical_analysis"],
                "size": "4.7GB", 
                "speed": "fast",
                "context": "4096"
            },
            "llama3.1:8b": {
                "tasks": ["general", "reasoning", "analysis"],
                "size": "4.9GB",
                "speed": "medium", 
                "context": "4096"
            },
            "deepseek-coder:6.7b": {
                "tasks": ["coding", "technical_docs", "programming"],
                "size": "3.8GB",
                "speed": "fast",
                "context": "4096"
            }
        }
    
    def _load_config(self, config_file: str = None) -> Dict:
        """Load local AI configuration"""
        if config_file is None:
            config_file = "workspace_corpus_config.json"
        
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                "local_ai_mode": False,
                "model": "claude-opus-4-1",
                "local_download_model": "qwen-research"
            }
    
    def list_available_models(self) -> List[Dict]:
        """List all available local models"""
        try:
            result = subprocess.run(
                ["ollama", "list"], 
                capture_output=True, 
                text=True, 
                timeout=10
            )
            
            if result.returncode != 0:
                return []
            
            models = []
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            
            for line in lines:
                if line.strip():
                    parts = line.split()
                    model_name = parts[0]
                    size = parts[2] if len(parts) > 2 else "unknown"
                    
                    # Add capability info if available
                    capabilities = self.model_capabilities.get(model_name, {
                        "tasks": ["general"],
                        "size": size,
                        "speed": "unknown",
                        "context": "unknown"
                    })
                    
                    models.append({
                        "name": model_name,
                        "size": size,
                        "capabilities": capabilities,
                        "available": True
                    })
            
            return models
            
        except Exception as e:
            self.logger.error(f"Error listing models: {e}")
            return []
    
    def check_model_available(self, model_name: str) -> bool:
        """Check if a specific model is available"""
        models = self.list_available_models()
        return any(m["name"] == model_name for m in models)
    
    def switch_model(self, model_name: str) -> bool:
        """Switch current active model"""
        if not self.check_model_available(model_name):
            self.logger.error(f"Model {model_name} not available")
            return False
        
        self.current_model = model_name
        self.logger.info(f"Switched to model: {model_name}")
        return True
    
    def query_model(self, prompt: str, model: str = None, timeout: int = 120) -> Dict:
        """Query local AI model with prompt"""
        if model is None:
            model = self.current_model
        
        start_time = time.time()
        
        try:
            self.logger.info(f"Querying {model} with prompt length: {len(prompt)}")
            
            cmd = ["ollama", "run", model, prompt]
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                timeout=timeout
            )
            
            end_time = time.time()
            duration = end_time - start_time
            
            if result.returncode == 0:
                return {
                    "success": True,
                    "response": result.stdout.strip(),
                    "model": model,
                    "duration": duration,
                    "tokens_estimated": len(result.stdout.split())
                }
            else:
                return {
                    "success": False,
                    "error": result.stderr,
                    "model": model,
                    "duration": duration
                }
                
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"Query timeout after {timeout}s",
                "model": model,
                "duration": timeout
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "model": model,
                "duration": 0
            }
    
    def corpus_expand(self, corpus_path: str, max_downloads: int = 25) -> Dict:
        """Use local AI for corpus expansion"""
        self.logger.info(f"Starting corpus expansion with {self.current_model}")
        
        # Import and use reference expander
        from .reference_expander import ReferenceExpander
        
        expander = ReferenceExpander(corpus_path)
        config = {
            "max_downloads": max_downloads,
            "local_ai_model": self.current_model
        }
        
        return expander.expand_corpus(config)
    
    def analyze_corpus_section(self, section_path: str, analysis_type: str = "general") -> Dict:
        """Analyze a corpus section using local AI"""
        from pathlib import Path
        
        section = Path(section_path)
        if not section.exists():
            return {"error": "Section not found"}
        
        # Sample files for analysis
        sample_files = []
        for file_path in section.rglob("*"):
            if file_path.is_file() and len(sample_files) < 3:
                try:
                    if file_path.suffix.lower() in ['.json', '.md', '.txt']:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()[:1000]  # First 1000 chars
                            sample_files.append({
                                "filename": file_path.name,
                                "content_preview": content
                            })
                except:
                    continue
        
        # Create analysis prompt
        prompt = f"""Analyze this research corpus section: {section.name}

Analysis type: {analysis_type}

Sample files:
{json.dumps(sample_files, indent=2)}

Provide a concise analysis focusing on:
1. Main research themes
2. Key findings or topics
3. Research quality indicators
4. Potential applications

Keep response under 150 words."""

        return self.query_model(prompt)
    
    def generate_research_summary(self, corpus_base: str) -> Dict:
        """Generate comprehensive research summary using local AI"""
        self.logger.info("Generating research summary with local AI")
        
        # Use corpus summarizer
        from .corpus_summarizer import CorpusSummarizer
        
        summarizer = CorpusSummarizer(corpus_base, self.current_model)
        return summarizer.create_comprehensive_summary()
    
    def get_model_status(self) -> Dict:
        """Get current model status and capabilities"""
        models = self.list_available_models()
        current_info = next((m for m in models if m["name"] == self.current_model), None)
        
        return {
            "current_model": self.current_model,
            "model_info": current_info,
            "available_models": len(models),
            "total_capabilities": list(set(
                task for model in models 
                for task in model["capabilities"]["tasks"]
            )),
            "config": self.config
        }
    
    def save_config(self, config_file: str = "workspace_corpus_config.json"):
        """Save current configuration"""
        self.config["local_download_model"] = self.current_model
        
        with open(config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
        
        self.logger.info(f"Configuration saved to {config_file}")

# Convenience functions for integration
def get_local_ai_manager() -> LocalAIManager:
    """Get configured local AI manager instance"""
    return LocalAIManager()

def query_local_ai(prompt: str, model: str = None) -> str:
    """Quick local AI query"""
    manager = get_local_ai_manager()
    result = manager.query_model(prompt, model)
    
    if result["success"]:
        return result["response"]
    else:
        return f"Error: {result['error']}"

def list_local_models() -> List[str]:
    """List available local model names"""
    manager = get_local_ai_manager()
    models = manager.list_available_models()
    return [m["name"] for m in models]

# Integration with corpus builder module
def integrate_with_corpus_builder():
    """Integrate local AI with corpus builder"""
    manager = get_local_ai_manager()
    
    # Add local AI methods to corpus builder module
    try:
        import sys
        from pathlib import Path
        
        module_path = Path(__file__).parent
        sys.path.insert(0, str(module_path))
        
        # Import corpus builder module
        import CORPUS_BUILDER_MODULE as cbm
        
        # Add local AI functionality
        cbm.local_ai = manager
        cbm.query_local_ai = query_local_ai
        cbm.list_local_models = list_local_models
        
        return True
        
    except Exception as e:
        logging.error(f"Integration failed: {e}")
        return False

if __name__ == "__main__":
    # CLI interface
    import argparse
    
    parser = argparse.ArgumentParser(description="Local AI Manager")
    parser.add_argument("--list-models", action="store_true", help="List available models")
    parser.add_argument("--status", action="store_true", help="Show current status")
    parser.add_argument("--query", help="Query current model")
    parser.add_argument("--model", help="Specify model to use")
    
    args = parser.parse_args()
    
    manager = LocalAIManager()
    
    if args.list_models:
        models = manager.list_available_models()
        print("Available Local Models:")
        for model in models:
            print(f"  {model['name']} ({model['size']}) - {', '.join(model['capabilities']['tasks'])}")
    
    elif args.status:
        status = manager.get_model_status()
        print(f"Current Model: {status['current_model']}")
        print(f"Available Models: {status['available_models']}")
        print(f"Capabilities: {', '.join(status['total_capabilities'])}")
    
    elif args.query:
        if args.model:
            manager.switch_model(args.model)
        
        result = manager.query_model(args.query)
        if result["success"]:
            print(f"Response ({result['duration']:.1f}s):")
            print(result["response"])
        else:
            print(f"Error: {result['error']}")
    
    else:
        parser.print_help()