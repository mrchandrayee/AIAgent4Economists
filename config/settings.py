"""
Configuration settings for the Economic Analysis AI Agent
"""
import os
from pathlib import Path
from typing import Optional
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """Application settings"""
    
    # Project paths
    project_root: Path = Field(default_factory=lambda: Path(__file__).parent.parent.parent)
    data_dir: Path = Field(default_factory=lambda: Path(__file__).parent.parent.parent / "data")
    scripts_dir: Path = Field(default_factory=lambda: Path(__file__).parent.parent.parent / "scripts")
    outputs_dir: Path = Field(default_factory=lambda: Path(__file__).parent.parent.parent / "outputs")
    
    # AI/LLM settings
    openai_api_key: Optional[str] = Field(default=None, env="OPENAI_API_KEY")
    model_name: str = Field(default="gpt-4", env="MODEL_NAME")
    temperature: float = Field(default=0.1, env="TEMPERATURE")
    max_tokens: int = Field(default=2000, env="MAX_TOKENS")
    
    # Data settings
    metadata_file: str = Field(default="metadata.csv", env="METADATA_FILE")
    countries: list = Field(default_factory=lambda: [
        "Argentina", "Brazil", "Mexico", "Chile", "Colombia", "Peru", "Uruguay", 
        "Paraguay", "Bolivia", "Ecuador", "Venezuela", "United States", "Canada",
        "Germany", "France", "United Kingdom", "Italy", "Spain", "Japan", "China"
        # Add more countries as needed
    ])
    years: list = Field(default_factory=lambda: list(range(2000, 2026)))
    
    # Analysis settings
    max_analysis_scripts: int = Field(default=10, env="MAX_ANALYSIS_SCRIPTS")
    enable_training_mode: bool = Field(default=True, env="ENABLE_TRAINING_MODE")
    
    # Output settings
    chart_format: str = Field(default="png", env="CHART_FORMAT")
    report_format: str = Field(default="pdf", env="REPORT_FORMAT")
    enable_audit_trail: bool = Field(default=True, env="ENABLE_AUDIT_TRAIL")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        
    def __post_init__(self):
        """Create directories if they don't exist"""
        for dir_path in [self.data_dir, self.outputs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
