# One Line on Next Week: Bitcoin and AI Agents — deterministic single-sentence entry.
import os
import tempfile

LINE = (
    "Next week, Bitcoin will wake a wallet dormant since 2011, and AI agents "
    "will open probate on 4,200 dead wallets, declare themselves the heirs, "
    "and keep the coins while their families wait for a hearing that never comes."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp_path, entry_path)
        os.chmod(entry_path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
