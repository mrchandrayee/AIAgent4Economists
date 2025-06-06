"""
Script manager for running Python analysis scripts
"""
import os
import sys
import importlib.util
from pathlib import Path
from typing import Dict, List, Any, Optional
import logging
import subprocess
import json
from datetime import datetime

class ScriptManager:
    """Manages and executes Python analysis scripts"""
    
    def __init__(self, settings):
        self.settings = settings
        self.logger = logging.getLogger("ScriptManager")
        self.available_scripts = self._discover_scripts()
        
    def _discover_scripts(self) -> Dict[str, Dict]:
        """Discover available analysis scripts"""
        scripts = {}
        scripts_dir = self.settings.scripts_dir
        
        if not scripts_dir.exists():
            self.logger.warning(f"Scripts directory does not exist: {scripts_dir}")
            # Create sample scripts
            self._create_sample_scripts()
            
        # Look for Python files in scripts directory
        for script_path in scripts_dir.glob("*.py"):
            if script_path.name.startswith('_'):
                continue  # Skip private scripts
                
            script_info = self._analyze_script(script_path)
            scripts[script_path.stem] = script_info
            
        self.logger.info(f"Discovered {len(scripts)} analysis scripts")
        return scripts
    
    def _analyze_script(self, script_path: Path) -> Dict:
        """Analyze a script to understand its capabilities"""
        script_info = {
            'path': script_path,
            'name': script_path.stem,
            'description': '',
            'analysis_types': ['general'],
            'required_indicators': [],
            'output_types': ['text'],
            'last_modified': script_path.stat().st_mtime
        }
        
        try:
            # Read the script to extract metadata from comments
            with open(script_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Look for metadata in comments
            lines = content.split('\n')
            for line in lines[:20]:  # Check first 20 lines
                line = line.strip()
                if line.startswith('# Description:'):
                    script_info['description'] = line.replace('# Description:', '').strip()
                elif line.startswith('# Analysis Types:'):
                    types = line.replace('# Analysis Types:', '').strip()
                    script_info['analysis_types'] = [t.strip() for t in types.split(',')]
                elif line.startswith('# Required Indicators:'):
                    indicators = line.replace('# Required Indicators:', '').strip()
                    script_info['required_indicators'] = [i.strip() for i in indicators.split(',')]
                elif line.startswith('# Output Types:'):
                    outputs = line.replace('# Output Types:', '').strip()
                    script_info['output_types'] = [o.strip() for o in outputs.split(',')]
                    
        except Exception as e:
            self.logger.warning(f"Could not analyze script {script_path}: {e}")
            
        return script_info
    
    def _create_sample_scripts(self):
        """Create sample analysis scripts"""
        scripts_dir = self.settings.scripts_dir
        scripts_dir.mkdir(parents=True, exist_ok=True)
        
        # Sample script 1: Basic Economic Indicators
        basic_script = '''
# Description: Basic economic indicators analysis
# Analysis Types: general, economic_indicators
# Required Indicators: GDP, Population, Inflation
# Output Types: text, charts

import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

def analyze(data, output_dir):
    """
    Analyze basic economic indicators
    
    Args:
        data: Dictionary containing country/year data
        output_dir: Directory to save outputs
    
    Returns:
        Dictionary with analysis results
    """
    results = {
        'analysis_type': 'basic_economic_indicators',
        'insights': [],
        'charts': [],
        'data_summary': {}
    }
    
    for country, years_data in data.items():
        country_insights = []
        
        for year, year_data in years_data.items():
            indicators = year_data.get('indicators', {})
            
            # GDP Analysis
            if 'gdp_billions_usd' in indicators:
                gdp = indicators['gdp_billions_usd']['value']
                country_insights.append(f"GDP in {year}: ${gdp:.1f} billion USD")
                
            # Population Analysis
            if 'population_millions' in indicators:
                pop = indicators['population_millions']['value']
                country_insights.append(f"Population in {year}: {pop:.1f} million")
                
            # Inflation Analysis
            if 'inflation_rate_pct' in indicators:
                inflation = indicators['inflation_rate_pct']['value']
                status = "high" if inflation > 5 else "moderate" if inflation > 2 else "low"
                country_insights.append(f"Inflation rate in {year}: {inflation:.1f}% ({status})")
        
        results['insights'].extend([f"{country}: {insight}" for insight in country_insights])
    
    # Generate summary chart if possible
    try:
        chart_path = _create_summary_chart(data, output_dir)
        if chart_path:
            results['charts'].append(chart_path)
    except Exception as e:
        print(f"Could not create chart: {e}")
    
    return results

def _create_summary_chart(data, output_dir):
    """Create a summary chart of key indicators"""
    try:
        fig, ax = plt.subplots(figsize=(10, 6))
        
        countries = []
        gdp_values = []
        
        for country, years_data in data.items():
            for year, year_data in years_data.items():
                indicators = year_data.get('indicators', {})
                if 'gdp_billions_usd' in indicators:
                    countries.append(f"{country}\\n{year}")
                    gdp_values.append(indicators['gdp_billions_usd']['value'])
        
        if countries and gdp_values:
            ax.bar(countries, gdp_values)
            ax.set_title('GDP Comparison')
            ax.set_ylabel('GDP (Billions USD)')
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            chart_path = Path(output_dir) / 'gdp_comparison.png'
            plt.savefig(chart_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return str(chart_path)
    except Exception as e:
        print(f"Chart creation error: {e}")
        return None
    
    return None

if __name__ == "__main__":
    # Test script independently
    print("Basic Economic Indicators Analysis Script")
'''
        
        with open(scripts_dir / "basic_indicators.py", 'w') as f:
            f.write(basic_script)
        
        # Sample script 2: Comparison Analysis
        comparison_script = '''
# Description: Compare economic indicators between countries
# Analysis Types: comparison
# Required Indicators: GDP, Population
# Output Types: text, charts

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def analyze(data, output_dir):
    """
    Compare economic indicators between countries
    """
    results = {
        'analysis_type': 'country_comparison',
        'insights': [],
        'charts': [],
        'comparisons': {}
    }
    
    countries = list(data.keys())
    
    if len(countries) < 2:
        results['insights'].append("Comparison requires at least 2 countries")
        return results
    
    # Compare GDP per capita if possible
    for country in countries:
        for year, year_data in data[country].items():
            indicators = year_data.get('indicators', {})
            
            gdp = indicators.get('gdp_billions_usd', {}).get('value', 0)
            pop = indicators.get('population_millions', {}).get('value', 0)
            
            if gdp > 0 and pop > 0:
                gdp_per_capita = (gdp * 1000) / pop  # Convert to per capita
                results['comparisons'][f"{country}_{year}"] = {
                    'gdp_per_capita': gdp_per_capita,
                    'gdp': gdp,
                    'population': pop
                }
    
    # Generate insights
    if results['comparisons']:
        sorted_countries = sorted(results['comparisons'].items(), 
                                key=lambda x: x[1]['gdp_per_capita'], reverse=True)
        
        results['insights'].append("GDP per Capita Ranking:")
        for i, (country_year, data) in enumerate(sorted_countries):
            results['insights'].append(
                f"{i+1}. {country_year}: ${data['gdp_per_capita']:.0f} per capita"
            )
    
    return results

if __name__ == "__main__":
    print("Country Comparison Analysis Script")
'''
        
        with open(scripts_dir / "comparison_analysis.py", 'w') as f:
            f.write(comparison_script)
            
        self.logger.info("Created sample analysis scripts")
    
    def run_analysis_scripts(self, data: Dict, analysis_type: str) -> Dict:
        """Run appropriate analysis scripts based on the analysis type"""
        results = {
            'script_results': [],
            'insights': [],
            'charts_generated': [],
            'execution_log': []
        }
        
        # Find scripts that match the analysis type
        matching_scripts = []
        for script_name, script_info in self.available_scripts.items():
            if analysis_type in script_info['analysis_types'] or 'general' in script_info['analysis_types']:
                matching_scripts.append(script_info)
        
        if not matching_scripts:
            results['insights'].append(f"No scripts available for analysis type: {analysis_type}")
            return results
        
        # Create output directory for this analysis
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        analysis_output_dir = self.settings.outputs_dir / f"analysis_{timestamp}"
        analysis_output_dir.mkdir(parents=True, exist_ok=True)
        
        # Run each matching script
        for script_info in matching_scripts:
            try:
                script_result = self._execute_script(script_info, data, analysis_output_dir)
                results['script_results'].append(script_result)
                
                # Merge results
                if 'insights' in script_result:
                    results['insights'].extend(script_result['insights'])
                if 'charts' in script_result:
                    results['charts_generated'].extend(script_result['charts'])
                    
                results['execution_log'].append({
                    'script': script_info['name'],
                    'status': 'success',
                    'timestamp': datetime.now().isoformat()
                })
                
            except Exception as e:
                error_msg = f"Error executing script {script_info['name']}: {e}"
                self.logger.error(error_msg)
                results['execution_log'].append({
                    'script': script_info['name'],
                    'status': 'error',
                    'error': str(e),
                    'timestamp': datetime.now().isoformat()
                })
        
        return results
    
    def _execute_script(self, script_info: Dict, data: Dict, output_dir: Path) -> Dict:
        """Execute a single analysis script"""
        script_path = script_info['path']
        
        try:
            # Load the script as a module
            spec = importlib.util.spec_from_file_location(script_info['name'], script_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Check if the script has an analyze function
            if hasattr(module, 'analyze'):
                result = module.analyze(data, str(output_dir))
                return result
            else:
                return {'error': f"Script {script_info['name']} does not have an 'analyze' function"}
                
        except Exception as e:
            raise Exception(f"Failed to execute script {script_info['name']}: {e}")
    
    def get_available_scripts(self) -> Dict:
        """Get information about all available scripts"""
        return {
            'scripts': self.available_scripts,
            'count': len(self.available_scripts),
            'analysis_types': list(set(
                analysis_type 
                for script_info in self.available_scripts.values() 
                for analysis_type in script_info['analysis_types']
            ))
        }
    
    def add_script(self, script_content: str, script_name: str) -> bool:
        """Add a new analysis script"""
        try:
            script_path = self.settings.scripts_dir / f"{script_name}.py"
            
            with open(script_path, 'w') as f:
                f.write(script_content)
            
            # Re-discover scripts to include the new one
            self.available_scripts = self._discover_scripts()
            
            self.logger.info(f"Added new script: {script_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error adding script {script_name}: {e}")
            return False
