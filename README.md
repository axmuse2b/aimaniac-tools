# aimaniac-tools

![OSS Club · Winter ’27](https://img.shields.io/badge/OSS%20Club-Winter%20%2727-blue)

Small, dependency-free open-source utilities from [aimaniac.org](https://aimaniac.org).

## jsonl-dedupe

Deduplicate JSON Lines streams by a key field, keeping the first (or last) record per key. Useful for cleaning event logs, scraped datasets, and agent transcripts before analysis.

```bash
python3 -m aimaniac_tools.jsonl_dedupe --key id input.jsonl > output.jsonl
cat input.jsonl | python3 -m aimaniac_tools.jsonl_dedupe --key id --keep last
```

The key may be a dotted path into nested objects, e.g. `--key user.id`. Records missing the key are passed through unchanged. Invalid JSON lines are reported on stderr and skipped (exit code 2 if any were skipped).

## Development

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
