# Contributing to fast-fps-metrics

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/Oleandr/fast-fps-metrics.git
   cd fast-fps-metrics
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e .
   ```

## Development Workflow

### Making Changes

1. Create a new branch for your feature or fix:
   ```bash
   git checkout -b my-feature
   ```

2. Make your changes and commit them:
   ```bash
   git add .
   git commit -m "Add my feature"
   ```

3. Push to your fork:
   ```bash
   git push origin my-feature
   ```

4. Create a Pull Request on GitHub

### Code Style

- Follow PEP 8 guidelines
- Use `black` for formatting: `black fast_fps_metrics/`
- Use `flake8` for linting: `flake8 fast_fps_metrics/`

### Testing

- Test your changes by building and running:
  ```bash
  pip install -e .
  python -c "import fast_fps_metrics; print(fast_fps_metrics.calculate_metrics([16.67]*100))"
  fast-fps-metrics sample_frametimes.txt
  ```

## Building from Source

```bash
pip install -e .
```

## Building Conda Package

```bash
conda-build recipe
```

## Pull Request Process

1. Ensure your code builds successfully: `pip install -e .`
2. Test the CLI and Python API
3. Update documentation if needed
4. Add descriptive commit messages
5. Reference any related issues

## Reporting Bugs

Please open an issue with:
- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)

## Suggesting Enhancements

Open an issue with:
- Clear description of the enhancement
- Motivation/use case
- Any implementation ideas

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
