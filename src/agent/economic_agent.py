"""
Core Economic Analysis AI Agent
"""
import re
import json
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from datetime import datetime

from config.settings import Settings
from data_manager.data_loader import DataLoader
from data_manager.script_manager import ScriptManager
from utils.logger import setup_logger

class EconomicAnalysisAgent:
    """Main AI Agent for Economic Analysis"""
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.logger = setup_logger("EconomicAgent")
        
        # Initialize components
        self.data_loader = DataLoader(settings)
        self.script_manager = ScriptManager(settings)
        
        # Analysis history for context
        self.analysis_history = []
        
        self.logger.info("Economic Analysis Agent initialized")
    
    def process_request(self, user_input: str) -> str:
        """Process user request and return response"""
        try:
            # Parse the user input
            parsed_request = self._parse_user_input(user_input)
            
            if not parsed_request:
                return self._get_help_response()
            
            # Extract analysis parameters
            countries = parsed_request.get('countries', [])
            years = parsed_request.get('years', [])
            analysis_type = parsed_request.get('analysis_type', 'general')
            
            if not countries or not years:
                return "❌ I need at least one country and year to perform analysis. Please specify both."
            
            # Validate inputs
            validation_result = self._validate_inputs(countries, years)
            if not validation_result['valid']:
                return f"❌ {validation_result['message']}"
            
            # Generate audit trail entry
            audit_entry = self._create_audit_entry(user_input, countries, years, analysis_type)
            
            # Perform the analysis
            analysis_result = self._perform_analysis(countries, years, analysis_type, audit_entry)
            
            # Store in history
            self.analysis_history.append({
                'timestamp': datetime.now(),
                'request': user_input,
                'countries': countries,
                'years': years,
                'result': analysis_result
            })
            
            return self._format_response(analysis_result)
            
        except Exception as e:
            self.logger.error(f"Error processing request: {e}")
            return f"❌ I encountered an error while processing your request: {str(e)}"
    
    def _parse_user_input(self, user_input: str) -> Optional[Dict]:
        """Parse user input to extract countries, years, and analysis type"""
        
        # Convert to lowercase for easier matching
        input_lower = user_input.lower()
        
        # Extract countries
        countries = []
        for country in self.settings.countries:
            if country.lower() in input_lower:
                countries.append(country)
        
        # Extract years
        years = []
        year_patterns = [
            r'\b(20\d{2})\b',  # 4-digit years starting with 20
            r'\b(\d{4})\b'     # Any 4-digit number
        ]
        
        for pattern in year_patterns:
            year_matches = re.findall(pattern, user_input)
            for year_str in year_matches:
                year = int(year_str)
                if 2000 <= year <= 2030:  # Reasonable year range
                    years.append(year)
        
        # Remove duplicates
        years = list(set(years))
        
        # Determine analysis type from keywords
        analysis_type = 'general'
        if any(word in input_lower for word in ['compare', 'comparison', 'vs', 'versus']):
            analysis_type = 'comparison'
        elif any(word in input_lower for word in ['trend', 'trends', 'over time', 'change']):
            analysis_type = 'trend'
        elif any(word in input_lower for word in ['gdp', 'growth', 'economic']):
            analysis_type = 'economic_indicators'
        
        if not countries and not years:
            return None
            
        return {
            'countries': countries,
            'years': years,
            'analysis_type': analysis_type,
            'original_input': user_input
        }
    
    def _validate_inputs(self, countries: List[str], years: List[int]) -> Dict:
        """Validate that we have data for the requested countries and years"""
        
        # Check if countries are supported
        unsupported_countries = [c for c in countries if c not in self.settings.countries]
        if unsupported_countries:
            return {
                'valid': False,
                'message': f"Sorry, I don't have data for: {', '.join(unsupported_countries)}. Supported countries include: {', '.join(self.settings.countries[:10])}..."
            }
        
        # Check if years are in range
        invalid_years = [y for y in years if y not in self.settings.years]
        if invalid_years:
            return {
                'valid': False,
                'message': f"Sorry, I don't have data for years: {', '.join(map(str, invalid_years))}. Available years: {min(self.settings.years)}-{max(self.settings.years)}"
            }
        
        return {'valid': True, 'message': 'Inputs are valid'}
    
    def _create_audit_entry(self, user_input: str, countries: List[str], years: List[int], analysis_type: str) -> Dict:
        """Create an audit trail entry for transparency"""
        return {
            'timestamp': datetime.now().isoformat(),
            'user_input': user_input,
            'parsed_countries': countries,
            'parsed_years': years,
            'analysis_type': analysis_type,
            'steps': []
        }
    
    def _perform_analysis(self, countries: List[str], years: List[int], analysis_type: str, audit_entry: Dict) -> Dict:
        """Perform the actual economic analysis"""
        
        results = {
            'countries': countries,
            'years': years,
            'analysis_type': analysis_type,
            'data': {},
            'insights': [],
            'charts_generated': [],
            'audit_trail': audit_entry
        }
        
        # Step 1: Load data
        audit_entry['steps'].append({
            'step': 1,
            'description': 'Loading economic data',
            'timestamp': datetime.now().isoformat()
        })
        
        for country in countries:
            for year in years:
                try:
                    data = self.data_loader.load_country_year_data(country, year)
                    if data is not None:
                        if country not in results['data']:
                            results['data'][country] = {}
                        results['data'][country][year] = data
                        
                except Exception as e:
                    self.logger.warning(f"Could not load data for {country} {year}: {e}")
                    results['insights'].append(f"⚠️ Data not available for {country} {year}")
        
        # Step 2: Run analysis scripts
        audit_entry['steps'].append({
            'step': 2,
            'description': 'Running analysis scripts',
            'timestamp': datetime.now().isoformat()
        })
        
        if results['data']:
            script_results = self.script_manager.run_analysis_scripts(
                results['data'], analysis_type
            )
            results.update(script_results)
        
        # Step 3: Generate insights
        audit_entry['steps'].append({
            'step': 3,
            'description': 'Generating insights and summary',
            'timestamp': datetime.now().isoformat()
        })
        
        insights = self._generate_insights(results)
        results['insights'].extend(insights)
        
        return results
    
    def _generate_insights(self, analysis_results: Dict) -> List[str]:
        """Generate insights from analysis results"""
        insights = []
        
        countries = analysis_results['countries']
        years = analysis_results['years']
        data = analysis_results['data']
        
        # Basic insights
        insights.append(f"📊 Analysis completed for {len(countries)} country(ies) across {len(years)} year(s)")
        
        if len(countries) == 1 and len(years) == 1:
            country = countries[0]
            year = years[0]
            insights.append(f"🎯 Focused analysis on {country} for {year}")
            
        elif len(countries) > 1:
            insights.append(f"🌍 Comparative analysis across: {', '.join(countries)}")
            
        elif len(years) > 1:
            insights.append(f"📈 Time series analysis from {min(years)} to {max(years)}")
        
        # Add data availability insights
        total_data_points = sum(len(year_data) for country_data in data.values() for year_data in country_data.values())
        if total_data_points > 0:
            insights.append(f"✅ Successfully loaded {total_data_points} data points")
        else:
            insights.append("❌ No data could be loaded for the specified parameters")
        
        return insights
    
    def _format_response(self, analysis_result: Dict) -> str:
        """Format the analysis result into a user-friendly response"""
        
        response_parts = []
        
        # Header
        countries_str = ", ".join(analysis_result['countries'])
        years_str = ", ".join(map(str, analysis_result['years']))
        response_parts.append(f"📈 **Analysis Results for {countries_str} ({years_str})**")
        response_parts.append("")
        
        # Insights
        if analysis_result['insights']:
            response_parts.append("🔍 **Key Insights:**")
            for insight in analysis_result['insights']:
                response_parts.append(f"   {insight}")
            response_parts.append("")
        
        # Charts info
        if analysis_result['charts_generated']:
            response_parts.append("📊 **Charts Generated:**")
            for chart in analysis_result['charts_generated']:
                response_parts.append(f"   📈 {chart}")
            response_parts.append("")
        
        # Audit trail info
        if self.settings.enable_audit_trail:
            audit_file = self._save_audit_trail(analysis_result['audit_trail'])
            response_parts.append(f"📋 **Audit Trail:** {audit_file}")
            response_parts.append("")
        
        # Next steps
        response_parts.append("💡 **What would you like to do next?**")
        response_parts.append("   • Ask for different countries or years")
        response_parts.append("   • Request a comparison analysis")
        response_parts.append("   • Get more detailed explanations")
        
        return "\n".join(response_parts)
    
    def _save_audit_trail(self, audit_trail: Dict) -> str:
        """Save audit trail to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"audit_trail_{timestamp}.json"
        filepath = self.settings.outputs_dir / "audit_trails" / filename
        
        # Create directory if it doesn't exist
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w') as f:
            json.dump(audit_trail, f, indent=2, default=str)
        
        return str(filepath)
    
    def _get_help_response(self) -> str:
        """Return help information"""
        return """
🤖 **Economic Analysis AI Agent - Help**

I can help you analyze economic data across countries and years. Here are some examples:

**Single Country Analysis:**
• "Run analysis on Argentina 2025"
• "Show me Brazil's economic data for 2020"

**Multi-Country Comparison:**
• "Compare Argentina and Brazil for 2020"
• "Analyze Mexico vs Chile for 2022"

**Time Series Analysis:**
• "Show GDP trends for Argentina from 2018 to 2023"
• "Analyze Brazil's economic changes over 2015-2020"

**Available Countries:** Argentina, Brazil, Mexico, Chile, Colombia, Peru, and more...
**Available Years:** 2000-2025

**Features:**
✅ Automated data retrieval
✅ Chart generation
✅ Detailed audit trails
✅ Educational explanations
✅ Trust & transparency

Just describe what you want to analyze and I'll take care of the rest!
        """
    
    def show_help(self):
        """Display help information"""
        print(self._get_help_response())
