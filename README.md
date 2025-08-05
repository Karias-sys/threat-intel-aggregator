# Threat Intelligence Aggregator Dashboard

A comprehensive threat intelligence analysis tool that consolidates data from multiple APIs (VirusTotal, AbuseIPDB, Shodan) into a unified Streamlit interface for security analysts.

## 🎯 Project Overview

This project aims to reduce IOC (Indicator of Compromise) triage time to ≤10 seconds by providing:

- **Multi-source IOC analysis** from leading threat intelligence APIs
- **PCAP file analysis** with network traffic IOC extraction
- **Interactive dashboard** with geographic visualization and timeline analysis
- **Watchlist management** for continuous monitoring
- **Risk scoring algorithms** with 0-100 composite scores
- **Performance optimization** for <100MB RAM usage on Streamlit Community Cloud

## 🏗️ Architecture

The application follows a modern Python package structure with:

- **API Layer**: Async clients for VirusTotal v3, AbuseIPDB, and Shodan APIs
- **Analytics Engine**: Risk scoring, PCAP analysis, and threat intelligence aggregation
- **Database Layer**: SQLModel-based SQLite caching with TTL
- **Visualization Layer**: PyDeck/Folium geo-mapping and timeline charts
- **Streamlit Dashboard**: Multi-page interface with tabbed results

## 🚀 Features

### IOC Analysis
- Support for IP addresses, domains, URLs, and file hashes (MD5, SHA1, SHA256, SHA512)
- Real-time threat intelligence from multiple sources
- Composite risk scoring with confidence metrics
- Geographic threat visualization
- Historical timeline analysis

### PCAP Analysis
- Network packet capture file analysis
- Automatic IOC extraction from network traffic
- Suspicious pattern detection
- Flow analysis and visualization
- Export capabilities for results

### Dashboard Components
- **Overview Tab**: Key metrics and risk assessment
- **Details Tab**: Raw API responses and detailed analysis
- **Timeline Tab**: Historical risk trends and analysis events
- **Map Tab**: Geographic threat distribution and visualization

## 📋 Implementation Plan

This repository contains a comprehensive implementation plan organized into 8 phases with 21 specialized task files:

### Phase 1: Project Foundation
- Modern Python packaging with pyproject.toml
- Development environment setup with quality tools

### Phase 2: Core API Integration
- IOC parsing with regex patterns
- Async API clients with rate limiting
- API orchestration and result aggregation

### Phase 3: Database Layer
- SQLModel schemas and relationships
- Intelligent caching with TTL
- CRUD operations for watchlists

### Phase 4: Analytics Engine
- Risk scoring algorithms
- PCAP analysis with PyShark
- Threat intelligence correlation

### Phase 5: Visualization Layer
- Streamlit multi-page dashboard
- Geographic visualization with PyDeck/Folium
- Timeline charts and trend analysis

### Phase 6: Security & Performance
- Input validation and sanitization
- Rate limiting and API key protection
- Performance optimization for cloud deployment

### Phase 7: Testing & Quality
- Comprehensive test suite with 80%+ coverage
- Quality assurance framework
- Performance benchmarking

### Phase 8: Documentation & Distribution
- Complete technical documentation
- Docker containerization
- CI/CD pipeline and release management

## 🛠️ Technology Stack

- **Framework**: Streamlit for web interface
- **Language**: Python 3.8+ with modern async/await patterns
- **Database**: SQLite with SQLModel ORM
- **APIs**: VirusTotal v3, AbuseIPDB, Shodan InternetDB
- **Visualization**: PyDeck, Folium, Plotly
- **Network Analysis**: PyShark for PCAP processing
- **Security**: Input validation, rate limiting, secure secrets management
- **Deployment**: Docker, CI/CD with GitHub Actions

## 📊 Performance Targets

- **Response Time**: <10 seconds for IOC queries
- **Memory Usage**: <100MB RAM on Streamlit Community Cloud
- **API Compliance**: Within free tier limits for all services
- **Cache Efficiency**: 24+ hour TTL for API responses
- **Test Coverage**: ≥80% across all modules

## 🔒 Security Features

- Comprehensive input validation and sanitization
- XSS and injection attack prevention
- Secure API key management with `.streamlit/secrets.toml`
- File upload security validation
- Rate limiting to prevent API abuse
- CORS and CSP header configuration

## 📁 Project Structure

```
threat-intel-aggregator/
├── Plan/                          # Implementation planning documents
│   ├── tasks/                     # Individual task files for specialized agents
│   ├── development_plan.md        # Original development plan
│   └── threat_intel_aggregator_PRD.md  # Product requirements
├── documentation/                 # Framework and API documentation
├── src/threat_intel_aggregator/   # Main application source code
├── tests/                         # Comprehensive test suite
├── docker/                        # Docker configuration files
├── scripts/                       # Build and deployment scripts
├── pyproject.toml                 # Modern Python packaging configuration
└── README.md                      # This file
```

## 🚀 Quick Start

*Note: Implementation is currently in planning phase. The `/Plan/tasks/` directory contains 21 detailed task files ready for specialized development agents to implement.*

1. **Review the implementation plan** in `/Plan/tasks/`
2. **Check the technical documentation** in `/documentation/`
3. **Follow the task sequence** from 01-21 for systematic implementation
4. **Each task file contains** complete code examples and specifications

## 🤝 Contributing

This project is designed for implementation by specialized development agents, with each task file containing:

- Complete technical specifications
- Working code examples
- Integration requirements
- Testing and quality criteria
- Performance considerations

## 📄 License

MIT License - See LICENSE file for details

## 🔗 Links

- **Documentation**: Comprehensive guides in `/documentation/`
- **Implementation Tasks**: Detailed specifications in `/Plan/tasks/`
- **API References**: External service documentation links in task files
- **Performance Benchmarks**: Target metrics and optimization strategies

---

*This project represents a production-ready threat intelligence analysis platform designed to streamline security analyst workflows and provide comprehensive IOC analysis capabilities.*