import os
import stat

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES] on [STACK], "
    "in strict TypeScript: strict mode on, no any, no unknown casts, no @ts-ignore, "
    "no non-null assertions, every function fully typed. Handle every error with a "
    "typed Result type \u2014 never swallow an error, never leave a catch empty. Write "
    "small pure modules, one job each, no dead code. Test every public function (unit: "
    "happy path, edge cases, error paths) and every user flow (integration). Gate: "
    "npm run build, tsc --noEmit, eslint and tests \u2014 all pass, zero errors, zero "
    "warnings; fix, never suppress. Verify: re-run the whole suite after the final "
    "fix, then prove it shipped by pasting the passing output of all four commands "
    "and listing every file changed. If any gate fails, the app is not shipped \u2014 "
    "report which gate and why. Reuse via [APP], [FEATURES], [STACK]; production "
    "variant adds E2E and accessibility checks."
)


def main():
    if not (1 <= len(ENTRY) <= 1000 and ENTRY.strip()):
        raise ValueError("entry must be 1-1000 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
