# Contributing to GEO Auditor

Thank you for your interest in contributing to GEO Auditor! 🎉

This document provides guidelines for contributing to this project.

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, etc.)
- **Code samples** if applicable

### Suggesting Enhancements

Enhancement suggestions are welcome! Please:

- Use a clear, descriptive title
- Provide detailed description of the proposed feature
- Explain why this would be useful
- Include examples if possible

### Pull Requests

1. **Fork the repository**
2. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Test your changes** thoroughly
5. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: description"
   ```
6. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Open a Pull Request**

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/geo-auditor.git
cd geo-auditor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .

# Run tests
python -m pytest tests/
```

## Coding Standards

### Python Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Add docstrings to all functions and classes
- Keep functions focused and small
- Maximum line length: 100 characters

### Documentation

- Update README.md if adding features
- Add docstrings to new functions
- Include code examples for new features
- Update type hints

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for good test coverage
- Test edge cases

## Project Structure Guidelines

### Core Library (`geo_auditor/`)

- **crawler.py**: Web crawling logic only
- **extractor.py**: HTML parsing and content extraction
- **features.py**: Feature computation from extracted content
- **scoring.py**: Scoring algorithms and retrieval simulation
- **suggestions.py**: Improvement recommendation logic
- **utils.py**: Helper functions (I/O, formatting, etc.)

### Keep It Simple

This is a **prototype project**. We prioritize:

✅ **Clarity** over cleverness  
✅ **Simplicity** over optimization  
✅ **Modularity** over monolithic code  
✅ **Readability** over performance  
✅ **Extensibility** over completeness  

## Commit Message Guidelines

Use clear, conventional commit messages:

```
type(scope): description

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation changes
- style: Code style changes (formatting, etc.)
- refactor: Code refactoring
- test: Adding or updating tests
- chore: Maintenance tasks

Examples:
feat(scoring): add semantic similarity scoring
fix(crawler): handle timeout errors properly
docs(readme): add installation instructions
```

## Areas We Need Help With

### High Priority

- 📊 Visualization improvements in Streamlit dashboard
- 🧪 More comprehensive test coverage
- 📝 Documentation improvements and examples
- 🐛 Bug fixes and error handling

### Medium Priority

- 🚀 Performance optimizations
- 🎯 New scoring metrics and features
- 📦 Better packaging and distribution
- 📊 CLI output formatting

### Future Ideas

- 🌐 JavaScript rendering support
- 🤖 ML-based scoring models
- 📈 Historical tracking
- 🔌 API endpoints
- 🔧 Chrome extension

## Questions?

Feel free to:

- Open an issue with your question
- Start a discussion in GitHub Discussions
- Reach out to maintainers

## Recognition

All contributors will be:

- Listed in the README
- Credited in release notes
- Acknowledged in the project

Thank you for making GEO Auditor better! 🚀
