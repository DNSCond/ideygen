# Ideygen

A lightweight Ed25519 key pair generator that outputs keys in multiple formats.

Fun Fact: Ideygen is a mixture of the words "idea" "keygen" and "Id",
its to generate an Ed25519 keypair.

## Quick Start

```bash
python ideygen.py
```
you need to have python installed.

## Output Files

The tool generates four files per identity:

| File                   | Format     | Use Case                      |
|------------------------|------------|-------------------------------|
| `{id}.hex.public.key`  | Hex string | Copy-paste, web interfaces    |
| `{id}.hex.private.key` | Hex string | Backup, environment variables |
| `{id}.b64.public.key`  | Base64     | JWT, API keys                 |
| `{id}.b64.private.key` | Base64     | Storage, configuration        |

Where `{id}` is a 16-character SHA256 fingerprint of your public key.

## Security Notes

- Private keys are stored unencrypted on disk.
- the private key is written to disk (or wherever python writes it to) without modifying file
  permissions. in HEX and Base64.
- Never commit `.private.key` files to version control.
- Run this on a secure private machine only.

## Requirements

```bash
pip install cryptography
```

## License

MIT License - Use at your own risk.

## Disclaimer

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
The author is not responsible for key loss, theft, or misuse.
