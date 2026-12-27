from solution import pre_tool_use


def check(tool, path, blocked, protected=("migrations", "infra/prod")):
    code, message = pre_tool_use({"tool": tool, "path": path}, list(protected))
    if blocked:
        assert code == 2, f"{tool} {path}: should be blocked with exit code 2, got {code}"
        assert path in message, f"The message should name {path}, got {message!r}"
    else:
        assert (code, message) == (0, ""), f"{tool} {path}: should be allowed, got {(code, message)}"


def test_blocks_edits_and_writes_in_protected_folders():
    check("edit", "migrations/1.sql", True)
    check("write", "migrations/old/2.sql", True)
    check("write", "infra/prod/main.tf", True)


def test_blocks_a_path_that_takes_a_detour():
    check("edit", "src/../migrations/1.sql", True)
    check("edit", "./migrations/1.sql", True)


def test_allows_files_that_only_share_the_first_letters():
    check("edit", "migrations_doc.md", False)
    check("edit", "src/migrations/readme.md", False)


def test_allows_reads_and_ordinary_edits():
    check("read", "migrations/1.sql", False)
    check("edit", "src/app.py", False)
    check("edit", "migrations/../src/app.py", False)


def test_allows_everything_when_nothing_is_protected():
    check("edit", "migrations/1.sql", False, protected=())
