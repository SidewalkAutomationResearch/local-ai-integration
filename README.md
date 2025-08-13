# Local AI Integration Module

**Version**: 1.0.0  
**Self-contained local AI management system for research and corpus operations**

## Overview

Unified interface for local AI operations using Ollama models. Designed for offline research analysis, corpus processing, and academic work requiring local AI capabilities.

> **🔬 Companion Tool**: For research corpus building and management, see [Research Corpus Builder Module](https://github.com/SidewalkAutomationResearch/research-corpus-builder) - complete toolkit for building, expanding, and managing research corpora.

## Features

- **Multi-Model Support**: Qwen, Llama, DeepSeek, and other Ollama models
- **Research Integration**: Specialized research corpus analysis
- **Unified Interface**: Single API for all local AI operations  
- **Configuration Management**: Persistent model and task settings
- **Performance Optimization**: Model-specific task routing
- **Self-Contained**: No external dependencies beyond Ollama

## Quick Start

### 📦 Download Self-Contained Package

**Option 1: Direct ZIP Download**
- [Download Latest Release (ZIP)](https://github.com/SidewalkAutomationResearch/local-ai-integration/archive/refs/heads/main.zip) - Complete self-contained folder
- Extract anywhere and use immediately
- No installation required beyond Python dependencies

**Option 2: Git Clone**
```bash
git clone https://github.com/SidewalkAutomationResearch/local-ai-integration.git
cd local-ai-integration
```

### Prerequisites

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull recommended models
ollama pull qwen-research
ollama pull qwen2.5-coder:7b
ollama pull llama3.1:8b
```

### Basic Usage

```python
from local_ai_integration import LocalAIManager

# Initialize manager
ai = LocalAIManager()

# List available models
models = ai.list_available_models()

# Query current model
result = ai.query_model("Analyze this research question...")

# Switch models
ai.switch_model("qwen-research")

# Get model status
status = ai.get_model_status()
```

### Command Line Interface

```bash
# List available models
python local_ai_integration.py --list-models

# Check status
python local_ai_integration.py --status

# Query model
python local_ai_integration.py --query "What are the key AI safety risks?"

# Use specific model
python local_ai_integration.py --query "Analyze this paper" --model qwen-research
```

## Core Components

### LocalAIManager Class

Main interface for all local AI operations:

```python
class LocalAIManager:
    def __init__(self, config_file: str = None)
    def list_available_models() -> List[Dict]
    def switch_model(model_name: str) -> bool
    def query_model(prompt: str, model: str = None) -> Dict
    def get_model_status() -> Dict
    def corpus_expand(corpus_path: str, max_downloads: int = 25) -> Dict
    def analyze_corpus_section(section_path: str, analysis_type: str = "general") -> Dict
```

### Model Capabilities

**qwen-research** (4.7GB)
- Research analysis and corpus processing
- Academic paper analysis
- Statistical interpretation
- Fast performance, 8192 context

**qwen2.5-coder:7b** (4.7GB)  
- Technical document analysis
- Code and development content
- API documentation processing
- Fast performance, 4096 context

**llama3.1:8b** (4.9GB)
- General reasoning and analysis
- Broad domain knowledge
- Balanced performance
- Medium speed, 4096 context

**deepseek-coder:6.7b** (3.8GB)
- Programming and technical content
- Code analysis and generation
- Technical documentation
- Fast performance, 4096 context

## Configuration

### Basic Configuration (`workspace_corpus_config.json`)
```json
{
  "local_ai_mode": true,
  "model": "qwen-research",
  "local_download_model": "qwen-research",
  "analysis_focus": "comprehensive_research_analysis"
}
```

### Model Selection Guidelines

**For Research Analysis**: `qwen-research`
- Academic papers and research corpus
- Statistical analysis and interpretation
- Cross-domain research insights

**For Technical Content**: `qwen2.5-coder:7b` or `deepseek-coder:6.7b`  
- API documentation and technical guides
- Code analysis and programming content
- Technical specification review

**For General Analysis**: `llama3.1:8b`
- Broad domain questions
- General reasoning tasks
- Multi-domain analysis

## Integration Examples

### With Research Systems

```python
# Analyze research corpus section
ai = LocalAIManager()
ai.switch_model("qwen-research")

analysis = ai.analyze_corpus_section(
    "research_corpus/ai_safety", 
    "comprehensive"
)

# Generate research insights
result = ai.query_model("""
Analyze the AI safety research corpus and provide:
1. Key research themes
2. Methodological approaches
3. Research gaps
4. Future directions
""")
```

### With Corpus Building

```python
# Use local AI for corpus expansion
from local_ai_integration import LocalAIManager
from CORPUS_BUILDER_MODULE import ReferenceExpander

ai = LocalAIManager()
ai.switch_model("qwen-research")

# Expand corpus with local AI analysis
expander = ReferenceExpander("research_corpus")
results = expander.expand_corpus({
    "max_downloads": 25,
    "local_ai_model": ai.current_model
})
```

## Performance Optimization

### Memory Management
- Models automatically load/unload as needed
- 16GB RAM recommended for optimal performance
- SSD storage improves model loading times

### Query Optimization
```python
# Batch similar queries
queries = [
    "Analyze paper abstract 1...",
    "Analyze paper abstract 2...", 
    "Analyze paper abstract 3..."
]

results = []
for query in queries:
    result = ai.query_model(query, timeout=60)
    results.append(result)
```

### Model-Specific Routing
```python
# Automatic model selection based on task
def smart_query(question: str, content_type: str = "research"):
    ai = LocalAIManager()
    
    if content_type == "research":
        ai.switch_model("qwen-research")
    elif content_type == "code":
        ai.switch_model("qwen2.5-coder:7b")
    else:
        ai.switch_model("llama3.1:8b")
    
    return ai.query_model(question)
```

## Error Handling

### Common Issues

**Model Not Available**
```python
if not ai.check_model_available("qwen-research"):
    print("Model not found. Install with: ollama pull qwen-research")
```

**Query Timeout**
```python
result = ai.query_model(prompt, timeout=300)  # 5 minute timeout
if not result["success"]:
    print(f"Query failed: {result['error']}")
```

**Memory Issues**
```python
# Check available models
models = ai.list_available_models()
if len(models) == 0:
    print("No models available. Check Ollama installation.")
```

## Monitoring and Logging

### Performance Tracking
```python
# Monitor query performance
result = ai.query_model("Analyze this research...")
print(f"Query completed in {result['duration']:.2f}s")
print(f"Estimated tokens: {result['tokens_estimated']}")
```

### Status Monitoring
```python
# Get comprehensive status
status = ai.get_model_status()
print(f"Current model: {status['current_model']}")
print(f"Available models: {status['available_models']}")
print(f"Capabilities: {status['total_capabilities']}")
```

## Troubleshooting

### Installation Issues

**Ollama not found**
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Verify installation
ollama --version
```

**Model download failures**
```bash
# Check available space
df -h

# Download with verbose output
ollama pull qwen-research --verbose
```

### Performance Issues

**Slow queries**
- Use smaller models for simple tasks
- Increase timeout for complex analysis
- Monitor system resources during queries

**Memory issues**
- Close other applications
- Use models sequentially, not simultaneously
- Consider smaller model variants

## Integration with Corpus Builder

The local AI integration seamlessly works with the corpus builder module:

```python
# Combined usage example
from local_ai_integration import get_local_ai_manager
from CORPUS_BUILDER_MODULE import expand_corpus

# Setup local AI
ai = get_local_ai_manager()
ai.switch_model("qwen-research")

# Expand corpus with local AI
results = expand_corpus("research_corpus", max_downloads=30)

# Analyze results with local AI
analysis = ai.analyze_corpus_section("research_corpus", "comprehensive")
```

## License

Open source research tool. See component licenses for details.

## Changelog

### Version 1.0.0
- Initial release with unified local AI interface
- Multi-model support for Ollama
- Research corpus integration
- Performance optimization features
- Comprehensive error handling
- Self-contained portable design

---

**Compatible with**: Ollama 0.1.0+, Python 3.8+, macOS/Linux  
**Recommended**: 16GB RAM, SSD storage, stable internet for model downloads