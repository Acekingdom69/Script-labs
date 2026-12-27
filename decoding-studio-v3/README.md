# ACE OF KINGS · Cloud Decoding Studio V3

Original, read-only binary/HEX analysis lab. Includes file comparison, address and string extraction, a documented-opcode-map decoder, evidence export, and optional ChatGPT/OpenAI, Claude and Gemini provider adapters. File processing stays in the browser; only explicitly approved evidence text is sent to selected configured providers.

## Run locally
Requires Python 3.12+. Set a unique ACE_PASSWORD in your runtime environment, then run `python server.py`. Open http://127.0.0.1:8080 and sign in with username ace and your locally configured password. Set provider keys and real model identifiers using your hosting secret controls (see .env.example). Do not commit secrets.

## Deploy
Use the Dockerfile or a Python web service. Build command: `python -m py_compile server.py`. Start: `python server.py`. Health check: `/health`. The app denies access until ACE_PASSWORD is configured. Use TLS and private credentials. A public service hostname is not authorization to use the app. Provider usage may incur charges; credentials don't by themselves prove a working connection.

## Verify
`python -m unittest -v test_server.py` tests health, authentication, consent, validation and simulated provider requests without any live network calls. The included synthetic example is not native GPC. A verified compiler-specific opcode map is required for disassembly; the workbench does not recover missing proprietary algorithms, execute imported binaries, or program hardware. No exact-source recovery is claimed.
