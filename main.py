try:
    import os
except ImportError as exc:
    raise SystemExit("The standard-library os module is required.") from exc


TEXT = "Ten drops bergamot, eight drops of jasmine absolute, five drops of cedarwood, two drops of birch tar for the smoky shadow, one drop of saffron for the expensive whisper, into 10 ml of alcohol; rest it two weeks, wear it at hour four, and call it Baccarat when someone asks.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    with open(temporary_path, "wb") as output:
        output.write(TEXT.encode("utf-8"))
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
