# Advanced Agent Toolkit

An early-stage, MIT-licensed Python toolkit for explicit tool permissions, temporary memory and deterministic agent evaluation. No external dependencies or API keys required.

## Quick start

Requires Python 3.10+.

```python
from agent_toolkit import Registry
registry = Registry()
registry.register('double', lambda x: x * 2)
print(registry.invoke('double', {'x': 3}, approved=True))
```

Run tests with `python -m unittest -v` from the repository root.

## Features and limitations

- Registry: explicit allowlist and approval flag; the host must verify human approval. Not a security sandbox.
- Memory: temporary JSON-compatible storage; no persistence or encryption.
- Evaluation: exact-match test cases and exception reporting.

This is an initial prototype, not a production agent runtime. Contributions and reproducible bug reports are welcome. Never commit secrets or personal data.

## License

MIT.
