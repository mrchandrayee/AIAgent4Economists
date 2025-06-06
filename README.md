# 🤖 Economic Analysis AI Agent

**An intelligent platform for automated economic analysis and research**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-MVP-orange.svg)](README.md)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Examples](#usage-examples)
- [Project Structure](#project-structure)
- [Data Management](#data-management)
- [Analysis Scripts](#analysis-scripts)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

The **Economic Analysis AI Agent** is a sophisticated MVP platform designed to automate repetitive and tedious economic analysis tasks. Built for economists and researchers, this agent leverages AI to intelligently fetch data, execute Python analysis scripts, and generate comprehensive reports with full transparency and audit trails.

### Problem Statement
- Economic analysis often involves repetitive data processing across multiple countries and years
- Manual analysis is time-consuming and error-prone
- Need for standardized, reproducible economic research workflows
- Lack of transparency in automated analysis tools

### Solution
An AI-powered agent that:
- Understands natural language queries about economic analysis
- Automatically retrieves relevant data from organized datasets
- Executes appropriate Python analysis scripts
- Generates professional reports with charts and audit trails
- Provides educational insights for learning and training

---

## ✨ Key Features

### 🧠 Intelligent Query Processing
- **Natural Language Interface**: Ask questions in plain English
- **Intent Recognition**: Automatically detects analysis type and parameters
- **Multi-Country/Multi-Year Support**: Seamlessly handles complex queries

### 📊 Automated Data Management
- **Smart Data Retrieval**: Finds relevant data based on country/year specifications
- **Metadata-Driven**: Uses structured metadata for efficient data discovery
- **Format Flexibility**: Supports Excel files with standardized structure

### 🐍 Extensible Analysis Engine
- **Python Script Integration**: Run existing economic analysis scripts
- **Modular Architecture**: Easy to add new analysis capabilities
- **Custom Analysis Types**: Support for comparison, trend, and indicator analysis

### 📈 Professional Reporting
- **Multi-Format Output**: Charts (PNG/SVG), Excel reports, PDF summaries
- **Interactive Visualizations**: Matplotlib, Plotly, and Seaborn integration
- **Audit Trails**: Complete transparency of all analysis steps

### 🎓 Educational Mode
- **Learning Support**: Detailed explanations of economic concepts
- **Method Transparency**: Shows how analysis is performed
- **Best Practices**: Incorporates economic research standards

---

## 🏗️ Architecture

```mermaid
graph LR
    A[User Input] --> B[Intent Classification]
    B --> C[Parameter Extraction]
    C --> D[Data Retrieval]
    D --> E[Script Execution]
    E --> F[Report Generation]
    F --> G[Output Delivery]
    
    B --> H[Analysis Type Detection]
    D --> I[Metadata Lookup]
    E --> J[Chart Generation]
    F --> K[Audit Trail]
```

### Core Components

| Component | Description | Responsibility |
|-----------|-------------|----------------|
| **Economic Agent** | Main orchestrator | Request processing, workflow management |
| **Data Loader** | Data management | Excel file loading, metadata handling |
| **Script Manager** | Analysis execution | Python script discovery and execution |
| **Logger** | Audit system | Comprehensive logging and audit trails |

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Windows/Linux/macOS support
- 2GB+ available disk space (for data storage)

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd AI-agent
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your configurations
# (OpenAI API key is optional for basic functionality)
```

---

## 🏃‍♂️ Quick Start

### Basic Usage
```bash
# Navigate to project directory
cd "path/to/AI agent"

# Run the agent
python src/main.py
```

### First Analysis
```
🤖 Economic Analysis AI Agent - MVP
==================================================
Welcome! I can help you with economic analysis across countries and years.
Examples:
- 'Run analysis on Argentina 2025'
- 'Compare Brazil and Argentina for 2020'
- 'Show GDP trends for Mexico from 2015-2020'

💬 Your question: Run analysis on Argentina 2025
```

---

## 📚 Usage Examples

### Single Country Analysis
```
💬 Your question: Run analysis on Argentina 2025

🤖 📈 Analysis Results for Argentina (2025)

🔍 Key Insights:
   📊 Analysis completed for 1 country(ies) across 1 year(s)
   🎯 Focused analysis on Argentina for 2025
   ✅ Successfully loaded 10 data points
   Argentina: GDP in 2025: $487.3 billion USD
   Argentina: Population in 2025: 45.8 million
   Argentina: Inflation rate in 2025: 8.4% (high)
```

### Multi-Country Comparison
```
💬 Your question: Compare Brazil and Argentina for 2020

🤖 📈 Analysis Results for Brazil, Argentina (2020)

🔍 Key Insights:
   📊 Analysis completed for 2 country(ies) across 1 year(s)
   🌍 Comparative analysis across: Brazil, Argentina
   GDP per Capita Ranking:
   1. Brazil_2020: $8,897 per capita
   2. Argentina_2020: $8,441 per capita
```

### Time Series Analysis
```
💬 Your question: Show GDP trends for Mexico from 2020-2023

🤖 📈 Analysis Results for Mexico (2020, 2021, 2022, 2023)

🔍 Key Insights:
   📊 Analysis completed for 1 country(ies) across 4 year(s)
   📈 Time series analysis from 2020 to 2023
   📊 Charts Generated:
   📈 /outputs/analysis_20250606_170432/gdp_comparison.png
```

---

## 📁 Project Structure

```
AI-agent/
├── 📄 README.md                 # Project documentation
├── 📄 requirements.txt          # Python dependencies
├── 📄 .env.example             # Environment template
├── 📁 config/                  # Configuration files
│   ├── __init__.py
│   └── settings.py             # Application settings
├── 📁 src/                     # Source code
│   ├── __init__.py
│   ├── main.py                 # Main application entry
│   ├── 📁 agent/               # Core AI agent
│   │   ├── __init__.py
│   │   └── economic_agent.py   # Main agent logic
│   ├── 📁 data_manager/        # Data handling
│   │   ├── __init__.py
│   │   ├── data_loader.py      # Excel data loading
│   │   └── script_manager.py   # Python script execution
│   └── 📁 utils/               # Utilities
│       ├── __init__.py
│       └── logger.py           # Logging system
├── 📁 data/                    # Economic data storage
│   ├── metadata.csv            # Data index file
│   └── *.xlsx                  # Country/year data files
├── 📁 scripts/                 # Analysis scripts
│   ├── basic_indicators.py     # Basic economic analysis
│   └── comparison_analysis.py  # Country comparison
├── 📁 outputs/                 # Generated reports
│   ├── 📁 analysis_*/          # Analysis results
│   ├── 📁 audit_trails/        # Transparency logs
│   └── 📁 logs/                # System logs
└── 📁 tests/                   # Test files
```

---

## 📊 Data Management

### Data Structure
- **Volume**: 2,500+ Excel files (75 countries × 26+ years)
- **Size**: ~15KB per file (20 rows × multiple columns)
- **Format**: Standardized Excel format with consistent indicators
- **Metadata**: CSV index for efficient data discovery

### Supported Economic Indicators
- GDP (Billions USD)
- Population (Millions)
- Inflation Rate (%)
- Unemployment Rate (%)
- Export/Import Values
- Foreign Direct Investment
- Interest Rates
- Exchange Rates
- Government Debt (% GDP)

### Data File Naming Convention
```
{country_name}_{year}.xlsx
Example: argentina_2025.xlsx, brazil_2020.xlsx
```

### Metadata Structure
```csv
country,year,filename,description,indicators
Argentina,2025,argentina_2025.xlsx,Economic data for Argentina 2025,GDP,Population,Inflation,Unemployment
Brazil,2020,brazil_2020.xlsx,Economic data for Brazil 2020,GDP,Population,Inflation,Unemployment
```

---

## 🔧 Analysis Scripts

### Script Development Guidelines

Each analysis script should include:
```python
# Description: Brief description of analysis
# Analysis Types: general, comparison, trend, economic_indicators
# Required Indicators: GDP, Population, Inflation
# Output Types: text, charts, excel

def analyze(data, output_dir):
    """
    Main analysis function
    
    Args:
        data: Dictionary containing country/year data
        output_dir: Directory to save outputs
    
    Returns:
        Dictionary with analysis results
    """
    # Your analysis logic here
    pass
```

### Available Scripts

| Script | Description | Analysis Types | Outputs |
|--------|-------------|----------------|---------|
| `basic_indicators.py` | Economic indicators analysis | general, economic_indicators | Charts, summaries |
| `comparison_analysis.py` | Multi-country comparison | comparison | Rankings, charts |

### Adding Custom Scripts

1. Create Python file in `scripts/` directory
2. Include required metadata comments
3. Implement `analyze(data, output_dir)` function
4. Return structured results dictionary
5. Restart agent to discover new script

---

## ⚙️ Configuration

### Environment Variables (.env)
```bash
# OpenAI API (optional for enhanced AI features)
OPENAI_API_KEY=your_key_here

# Model Configuration
MODEL_NAME=gpt-4
TEMPERATURE=0.1
MAX_TOKENS=2000

# Data Configuration
METADATA_FILE=metadata.csv

# Analysis Configuration
MAX_ANALYSIS_SCRIPTS=10
ENABLE_TRAINING_MODE=true

# Output Configuration
CHART_FORMAT=png
REPORT_FORMAT=pdf
ENABLE_AUDIT_TRAIL=true
```

### Supported Countries
Argentina, Brazil, Mexico, Chile, Colombia, Peru, Uruguay, Paraguay, Bolivia, Ecuador, Venezuela, United States, Canada, Germany, France, United Kingdom, Italy, Spain, Japan, China, and more...

### Supported Years
2000-2025 (extendable based on data availability)

---

## 🤝 Contributing

We welcome contributions from economists, data scientists, and developers!

### Development Setup
1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Make changes and test thoroughly
4. Commit changes: `git commit -m 'Add amazing feature'`
5. Push to branch: `git push origin feature/amazing-feature`
6. Open Pull Request

### Contribution Areas
- 📊 New analysis scripts
- 🌍 Additional country data
- 🔧 Performance improvements
- 📚 Documentation enhancements
- 🧪 Test coverage expansion

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🆘 Support

- **Issues**: Report bugs and request features via GitHub Issues
- **Documentation**: Check the `/docs` folder for detailed guides
- **Community**: Join discussions in GitHub Discussions

---

## 🔮 Roadmap

### Version 1.1 (Next Release)
- [ ] Web interface using Streamlit
- [ ] Advanced AI integration with OpenAI
- [ ] Real-time data fetching APIs
- [ ] Enhanced visualization options

### Version 2.0 (Future)
- [ ] Multi-language support
- [ ] Machine learning predictions
- [ ] Collaborative analysis features
- [ ] Cloud deployment options

---

**Built with ❤️ for economists and data enthusiasts**

*Making economic analysis accessible, transparent, and efficient.*
