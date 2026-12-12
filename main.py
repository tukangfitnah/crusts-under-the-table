# Two plates, one heartbreak, five stars — reviewed by the dog who eats both dinners.
import os

LINE = "★★★★★ Since she moved out in March, he still sets two plates, stares at hers, then slides it to me. Sad roommate. I hope he never gets over her."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
