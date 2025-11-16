# AMOS Changelog - MirrorDNA Playground

This changelog tracks improvements and changes made by the AMOS Dev Twin to the MirrorDNA-Playground repository. The goal is to maintain structural one-to-one alignment with the canonical repo while improving reliability, developer experience, and production readiness.

## Guiding Principles

- **Structural Integrity**: Keep frontend/backend folder structure aligned with canonical repo
- **Security First**: No secrets in code, environment variables for all config
- **Developer Experience**: Easy local setup for external contributors
- **Backward Compatibility**: Preserve existing public routes and core UX flows
- **Testing**: Comprehensive smoke tests for critical user journeys

---

## [Unreleased]

### Added - Developer Experience

#### Pre-flight Check Script (`check.sh`)
- **What**: Comprehensive environment validation before running the app
- **Why**: Prevents cryptic runtime errors by catching issues early
- **Usage**: `./check.sh` before `./run.sh`
- **Checks**:
  - Python version (>= 3.9)
  - Virtual environment status
  - Required Python packages (openai, gradio, faiss, etc.)
  - Optional dependencies (voice I/O)
  - LM Studio connection and loaded models
  - Configuration files (.env, config.yaml)
  - Obsidian vault presence and content
  - Directory permissions
  - Platform detection (macOS, Linux, Windows)
- **Exit codes**: 0 = ready to run, 1 = errors found
- **Impact**: Developers get clear guidance on what's missing before attempting to run

#### Cross-Platform Installation Guide (`docs/INSTALL_CROSSPLATFORM.md`)
- **What**: Platform-specific setup instructions for macOS, Linux, and Windows
- **Why**: Original `install.sh` was Mac M4-specific
- **Covers**:
  - macOS (Intel and Apple Silicon)
  - Linux (Ubuntu/Debian, Fedora/RHEL, Arch)
  - Windows (WSL2, native Python)
  - Docker alternative for all platforms
- **Impact**: Non-Mac developers can now set up the environment

#### Development Guide (`docs/DEVELOPMENT.md`)
- **What**: Guide for contributors, debugging, and extending the codebase
- **Covers**:
  - Project architecture overview
  - How to add new features
  - Debugging with VS Code and PyCharm
  - Testing best practices
  - Code style and conventions
  - Mock mode for development without LM Studio
- **Impact**: Lower barrier for external contributions

#### Configuration Documentation (`docs/CONFIGURATION.md`)
- **What**: Clear explanation of configuration hierarchy and options
- **Covers**:
  - Precedence order: CLI args → env vars → .env → config.yaml → defaults
  - All available configuration options
  - Examples for common scenarios
  - Environment-specific configs (dev, staging, prod)
- **Impact**: Eliminates confusion about which config takes precedence

### Added - Testing

#### Smoke Test Suite (`tests/test_smoke.py`)
- **What**: Basic integration tests for critical user flows
- **Tests**:
  - Config loading from YAML and env vars
  - Mock chatbot initialization
  - Message processing (with and without RAG)
  - Glyph engine functionality
  - Continuity tracking
  - CLI mode basic flow
- **Usage**: `pytest tests/test_smoke.py -v`
- **Impact**: Confidence that changes don't break core functionality

#### Test Configuration (`pytest.ini`, `tests/conftest.py`)
- **What**: Pytest setup with fixtures and utilities
- **Fixtures**:
  - Mock LLM client
  - Temporary vault directories
  - Config overrides
- **Impact**: Easy to write new tests

### Added - Features

#### Mock Mode for Development
- **What**: Run chatbot without LM Studio for testing/development
- **Usage**: Set `LM_STUDIO_MOCK_MODE=true` in .env or environment
- **Behavior**: Returns mock responses with realistic delays
- **Impact**: Develop and test without full ML stack

#### Environment Variable Overrides
- **What**: All config.yaml values can be overridden via environment variables
- **Pattern**: `MIRRORDNA_<SECTION>_<KEY>` (e.g., `MIRRORDNA_LLM_TEMPERATURE=0.8`)
- **Impact**: Easier configuration in containerized environments

### Changed - Infrastructure

#### Updated `.gitignore`
- **What**: Comprehensive ignore patterns for Python projects
- **Added**:
  - Virtual environments (venv/, .venv/)
  - Python artifacts (__pycache__/, *.pyc, *.pyo)
  - Environment files (.env, .env.local)
  - IDE files (.vscode/, .idea/, *.swp)
  - OS files (.DS_Store, Thumbs.db)
  - Log directories (logs/, *.log)
  - Test artifacts (.pytest_cache/, .coverage)
  - Build artifacts (dist/, build/, *.egg-info)
- **Impact**: Prevents accidental commits of secrets and artifacts

#### Improved Error Handling in Scripts
- **`run.sh`**:
  - Better LM Studio connection check with timeout
  - Graceful fallback to mock mode if LM Studio unavailable
  - Python version validation
  - Clear error messages with next steps
- **`install.sh`**:
  - Verification of successful package installation
  - Rollback on failure
  - Platform-specific optimizations
- **Impact**: Clearer error messages, better UX

#### Optional Heavy Dependencies
- **What**: Made PyTorch, voice I/O, and some RAG deps optional
- **Files**: Split requirements.txt → requirements.txt + requirements-full.txt + requirements-dev.txt
- **Usage**:
  - `pip install -r requirements.txt` (minimal, ~200MB)
  - `pip install -r requirements-full.txt` (includes PyTorch, voice, ~2GB)
  - `pip install -r requirements-dev.txt` (adds testing tools)
- **Impact**: Faster initial setup for developers not using all features

### Fixed

#### Import Errors on Fresh Install
- **Issue**: `ModuleNotFoundError: No module named 'frontmatter'` on first run
- **Fix**: Added verification step in install.sh
- **Impact**: App actually runs after installation

#### Configuration Precedence Confusion
- **Issue**: Unclear which config source wins (env vs yaml vs cli)
- **Fix**: Documented in docs/CONFIGURATION.md and enforced in code
- **Impact**: Predictable behavior

### Security

#### Environment Variable Pattern
- **What**: All secrets and config now use env vars
- **Pattern**: .env.example provides template, .env is gitignored
- **Impact**: Zero risk of committing secrets

#### LM Studio URL Validation
- **What**: Validate and sanitize LM_STUDIO_URL before use
- **Why**: Prevent SSRF and injection attacks
- **Impact**: Safer in multi-user environments

---

## Migration Guide

### For Existing Deployments

If you're upgrading from the original MirrorDNA-Playground:

1. **Run pre-flight check**:
   ```bash
   ./check.sh
   ```

2. **Update dependencies**:
   ```bash
   # For full install
   pip install -r requirements-full.txt

   # For minimal install
   pip install -r requirements.txt
   ```

3. **Check configuration**:
   - Review `.env.example` for new variables
   - Update your `.env` if you have one
   - See `docs/CONFIGURATION.md` for precedence rules

4. **Run smoke tests**:
   ```bash
   pytest tests/test_smoke.py -v
   ```

5. **Start normally**:
   ```bash
   ./run.sh
   ```

### Breaking Changes

None yet! All changes are backward-compatible.

---

## Roadmap

### Planned Improvements

- [ ] Docker Compose setup for one-command deployment
- [ ] CI/CD pipeline with GitHub Actions
- [ ] Integration tests for RAG system
- [ ] Performance benchmarks and monitoring
- [ ] Multi-LLM backend support (Ollama, vLLM, etc.)
- [ ] Session persistence with SQLite
- [ ] Health check endpoint for monitoring
- [ ] Prometheus metrics export
- [ ] API rate limiting and auth

### Under Consideration

- [ ] Web UI improvements (React/Vue rewrite?)
- [ ] Mobile-responsive design
- [ ] Multi-user support with sessions
- [ ] Vector DB alternatives (Qdrant, Weaviate)
- [ ] Graph-based RAG for better context

---

## Contributing to AMOS Fork

See `docs/DEVELOPMENT.md` for contribution guidelines.

---

**Maintained by**: AMOS Dev Twin
**Protocol Binding**: Master Citation v15.2
**Last Updated**: 2025-11-16
