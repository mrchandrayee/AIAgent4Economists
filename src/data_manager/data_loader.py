"""
Data loader for economic analysis
Handles loading and preprocessing of Excel files
"""
import pandas as pd
from pathlib import Path
from typing import Optional, Dict, Any
import logging

class DataLoader:
    """Handles loading economic data from Excel files"""
    
    def __init__(self, settings):
        self.settings = settings
        self.logger = logging.getLogger("DataLoader")
        self.metadata = self._load_metadata()
        
    def _load_metadata(self) -> Optional[pd.DataFrame]:
        """Load metadata file that maps countries/years to file paths"""
        metadata_path = self.settings.data_dir / self.settings.metadata_file
        
        if not metadata_path.exists():
            self.logger.warning(f"Metadata file not found: {metadata_path}")
            # Create a sample metadata file
            self._create_sample_metadata()
            return None
            
        try:
            return pd.read_csv(metadata_path)
        except Exception as e:
            self.logger.error(f"Error loading metadata: {e}")
            return None
    
    def _create_sample_metadata(self):
        """Create a sample metadata file for demonstration"""
        metadata_path = self.settings.data_dir / self.settings.metadata_file
        
        # Create sample metadata structure
        sample_data = []
        for country in self.settings.countries[:5]:  # First 5 countries
            for year in range(2020, 2026):  # Recent years
                sample_data.append({
                    'country': country,
                    'year': year,
                    'filename': f"{country.lower().replace(' ', '_')}_{year}.xlsx",
                    'description': f"Economic data for {country} {year}",
                    'indicators': 'GDP,Population,Inflation,Unemployment'
                })
        
        df = pd.DataFrame(sample_data)
        df.to_csv(metadata_path, index=False)
        self.logger.info(f"Created sample metadata file: {metadata_path}")
        
        # Also create sample data files
        self._create_sample_data_files(df)
    
    def _create_sample_data_files(self, metadata_df: pd.DataFrame):
        """Create sample Excel files for demonstration"""
        import numpy as np
        
        for _, row in metadata_df.iterrows():
            filepath = self.settings.data_dir / row['filename']
            
            # Create sample economic data
            sample_data = {
                'Indicator': ['GDP (Billions USD)', 'Population (Millions)', 'Inflation Rate (%)', 
                             'Unemployment Rate (%)', 'Export (Billions USD)', 'Import (Billions USD)',
                             'FDI Inflow (Billions USD)', 'Interest Rate (%)', 'Exchange Rate',
                             'Government Debt (% GDP)'],
                'Value': [
                    np.random.uniform(100, 2000),  # GDP
                    np.random.uniform(10, 200),    # Population
                    np.random.uniform(1, 15),      # Inflation
                    np.random.uniform(3, 20),      # Unemployment
                    np.random.uniform(50, 500),    # Export
                    np.random.uniform(40, 450),    # Import
                    np.random.uniform(1, 50),      # FDI
                    np.random.uniform(1, 10),      # Interest Rate
                    np.random.uniform(0.5, 30),    # Exchange Rate
                    np.random.uniform(20, 100)     # Government Debt
                ],
                'Unit': ['Billions USD', 'Millions', '%', '%', 'Billions USD', 'Billions USD',
                        'Billions USD', '%', 'Local Currency per USD', '% of GDP'],
                'Source': ['World Bank'] * 10,
                'Year': [row['year']] * 10
            }
            
            df = pd.DataFrame(sample_data)
            df.to_excel(filepath, index=False)
            
        self.logger.info(f"Created {len(metadata_df)} sample data files")
    
    def load_country_year_data(self, country: str, year: int) -> Optional[Dict[str, Any]]:
        """Load data for a specific country and year"""
        
        if self.metadata is None:
            self.logger.warning("No metadata available")
            return None
            
        # Find the file for this country/year
        mask = (self.metadata['country'] == country) & (self.metadata['year'] == year)
        matching_rows = self.metadata[mask]
        
        if matching_rows.empty:
            self.logger.warning(f"No data file found for {country} {year}")
            return None
            
        filename = matching_rows.iloc[0]['filename']
        filepath = self.settings.data_dir / filename
        
        if not filepath.exists():
            self.logger.warning(f"Data file does not exist: {filepath}")
            return None
            
        try:
            # Load the Excel file
            df = pd.read_excel(filepath)
            
            # Convert to dictionary format
            data = {
                'country': country,
                'year': year,
                'filename': filename,
                'data': df.to_dict('records'),
                'indicators': self._extract_indicators(df),
                'summary': self._generate_summary(df)
            }
            
            self.logger.info(f"Successfully loaded data for {country} {year}")
            return data
            
        except Exception as e:
            self.logger.error(f"Error loading data for {country} {year}: {e}")
            return None
    
    def _extract_indicators(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Extract key economic indicators from the dataframe"""
        indicators = {}
        
        if 'Indicator' in df.columns and 'Value' in df.columns:
            for _, row in df.iterrows():
                indicator_name = row['Indicator']
                value = row['Value']
                
                # Clean up indicator name for use as key
                key = indicator_name.lower().replace(' ', '_').replace('(', '').replace(')', '').replace('%', 'pct')
                indicators[key] = {
                    'name': indicator_name,
                    'value': value,
                    'unit': row.get('Unit', ''),
                    'source': row.get('Source', '')
                }
        
        return indicators
    
    def _generate_summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Generate a summary of the loaded data"""
        return {
            'total_indicators': len(df),
            'columns': list(df.columns),
            'data_types': df.dtypes.to_dict(),
            'has_numeric_data': any(df.select_dtypes(include=['number']).columns),
            'missing_values': df.isnull().sum().to_dict()
        }
    
    def get_available_countries(self) -> list:
        """Get list of available countries"""
        if self.metadata is not None:
            return sorted(self.metadata['country'].unique().tolist())
        return []
    
    def get_available_years(self) -> list:
        """Get list of available years"""
        if self.metadata is not None:
            return sorted(self.metadata['year'].unique().tolist())
        return []
    
    def get_data_info(self) -> Dict[str, Any]:
        """Get information about available data"""
        if self.metadata is None:
            return {'error': 'No metadata available'}
            
        return {
            'total_files': len(self.metadata),
            'countries': self.get_available_countries(),
            'years': self.get_available_years(),
            'country_count': len(self.get_available_countries()),
            'year_range': f"{min(self.get_available_years())}-{max(self.get_available_years())}"
        }
