# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it
responsibly by opening a private issue or contacting the maintainer directly.

## Security Best Practices for This Bot

1. **Never hardcode tokens or secrets** — use environment variables via `.env`
2. **Never commit `.env` files** — they are excluded via `.gitignore`
3. **Rotate tokens immediately** if they are ever exposed in version control
4. **Use the principle of least privilege** — only request the Discord intents
   and permissions your bot actually needs
5. **Validate and sanitize user input** before processing or echoing it
