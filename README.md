# LyricGuard Responsible Lyric Analytics

## LyricGuard

Analyzes user-owned lyric drafts for repetition, readability, sentiment balance, and potentially harmful language without generating replacement lyrics.

```mermaid
flowchart LR
A[Music representation] --> M[ML or analytical engine] --> R[Explainable music output]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

Creates `artifacts/lyric_report.json`. Included data is synthetic or text-only. Use only audio and lyrics for which you have permission. This is an educational music-technology prototype, not medical, psychological, copyright, or professional mastering advice.

## License

MIT
