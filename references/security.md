# Security notes (hardened build)

What this build pins, what it contacts, and what runs only with your go-ahead.
Nothing here asks for administrator rights, API keys, tokens, cookies or access
to SSH keys, `.env` files or agent configuration.

## External resources — complete list

| Resource | When | Verification before use |
|---|---|---|
| `https://codeload.github.com/paullabs/historias-em-codigo/zip/684de45f493fdefe72446da9e629aa25aa410715` (the engine, ~18 MB) | `S setup`, only if the engine is not already installed | Download is streamed with a 64 MiB cap; SHA-256 must equal `2fa0f3dc94037205fe7e136850f990d3c871ba611db77d2ea48838b12311ebff` or setup stops and installs nothing. ZIP paths are checked against the temp folder before extraction. |
| PyPI (`pypi.org`, index used by pip) | `S setup --install` | Only `scripts/requirements.lock`: exact versions and published wheel SHA-256 for every package, installed with `--require-hashes --only-binary=:all:`. CPython 3.10–3.13 wheels for Windows/macOS/Linux. No source builds, so no unpinned build backends are fetched. |
| `https://huggingface.co/Systran/faster-whisper-small.en` @ `d1d751a5f8271d482d14ca55d9e2deeebbae577f` (English voice, ~485 MB) | First `S voice --lang en` | `scripts/model_locks.json`: `snapshot_download` at that revision, then SHA-256 of `config.json`, `model.bin`, `tokenizer.json`, `vocabulary.txt` must match before the model is loaded at all. Public repo, no token needed or sent. |
| `https://huggingface.co/Systran/faster-whisper-small` @ `536b0662742c02347bc0e980a01041f333bce120` (other languages, ~485 MB) | First `S voice --lang <other>` | Same as above. |
| `https://huggingface.co/mlx-community/whisper-large-v3-turbo` @ `a4aaeec0636e6fef84abdcbe3544cb2bf7e9f6fb` (~1.6 GB) | Only on macOS, only if the faster-whisper path is unavailable (original fallback) | Downloaded at the pinned revision to a local path, SHA-256 of `config.json` + `weights.safetensors` verified, then that local path (never the moving branch) is handed to `mlx_whisper`. |

No other network destinations are used by the code. Blender, FFmpeg and Python
are looked for locally (`BLENDER` env var, `PATH`, standard install folders);
`S check` only *names* download sources for missing tools and the workflow asks
you before installing anything.

Model formats: the Systran models are CTranslate2 (`model.bin`, its own binary
weight format loaded by the CTranslate2 C++ library, plus JSON config/tokenizer)
— not Python pickle. The MLX model is `weights.safetensors`, tensor data with no
embedded code. In both cases the SHA-256 check runs *before* any loader parses
the files. There is no `pickle`/`torch.load` in this workflow.

## Environment forwarded to subprocesses

Subprocesses inherit only an allowlist (`_ENV_ALLOW` in `scripts/short.py`):
`PATH`, home/profile and temp locations, locale/timezone, Windows system vars,
the Hugging Face *cache* locations (`HF_HOME`, `HF_HUB_CACHE`, `HF_HUB_OFFLINE`),
`BLENDER`, `SHORTS_HOME`, `SHORTS_GPU`, `CPU`, and the locked-model settings the
skill itself sets (`VOICE_LANG`, `WHISPER_*`, `MLX_*`). Everything else — API
keys, cloud credentials, tokens — stays out. If Blender/FFmpeg on an exotic
setup needs one more variable, add it to that list deliberately; do not replace
the allowlist with the full environment.

## What this does not fix

- The engine and your project scenes (`plano.py`, `mundo.py`, `cena2d.py`,
  `som/cena.py`) are Python code that runs on your machine by design. Read
  generated scenes before `S draft`/`S final`, especially anything copied from
  a web source.
- An engine already sitting in `~/.2-5d-skill/engine` from before this build
  was not re-verified. Delete that folder and run `S setup` again to get the
  hash-checked copy.
- Hashes in `requirements.lock` and `model_locks.json` were recorded from PyPI
  and Hugging Face over TLS on 2026-12-26. They prove the bytes are the ones
  audited then; keep updating them deliberately, never ad hoc.
- To validate this build yourself, do it in an isolated VM/container with no
  credentials: unzip, `sha256sum` the engine zip path above, create the venv
  via `S setup --install`, and run one `S voice` on a throwaway recording.
