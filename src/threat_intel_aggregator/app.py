"""
Main Streamlit application for Threat Intelligence Aggregator Dashboard.
"""

import sys
import subprocess
from pathlib import Path


def main():
    """Console script entry point for threat-intel-aggregator command."""
    app_path = Path(__file__).resolve()
    
    # Run streamlit with this app
    cmd = [sys.executable, "-m", "streamlit", "run", str(app_path)]
    
    # Pass through any command line arguments
    if len(sys.argv) > 1:
        cmd.extend(sys.argv[1:])
    
    subprocess.run(cmd)


if __name__ == "__main__":
    # Basic Streamlit app placeholder for development
    import streamlit as st
    
    st.title("🔍 Threat Intelligence Aggregator Dashboard")
    st.markdown("---")
    
    st.info("📋 **Development Status**: Task 01 Complete - Package Structure Initialized")
    
    st.markdown("""
    ### 🏗️ Package Structure Created
    - ✅ Modern Python packaging with pyproject.toml
    - ✅ Source layout with `src/threat_intel_aggregator/`
    - ✅ Console script entry point
    - ✅ Comprehensive dependency management
    
    ### 🚀 Next Steps
    - Task 02: Development Environment Setup
    - Task 03: IOC Parser Implementation  
    - Task 04: API Clients Development
    """)
    
    st.markdown("---")
    st.caption("Built with ❤️ for cybersecurity professionals")