import nox

nox.options.default_venv_backend = "uv|virtualenv"


def _install_locked(session: nox.Session) -> None:
    """Install the exact dependencies pinned in ``uv.lock``.

    ``uv sync`` installs into the virtual environment created by Nox
    (via ``UV_PROJECT_ENVIRONMENT``) instead of a project ``.venv``,
    so that ``session.run("nikola", ...)`` uses the locked versions.
    """
    session.run_install(
        "uv",
        "sync",
        "--locked",
        "--no-dev",
        env={"UV_PROJECT_ENVIRONMENT": session.virtualenv.location},
        external=True,
    )


@nox.session
def build(session: nox.Session) -> None:
    """Build the site with Nikola."""
    _install_locked(session)
    session.run("nikola", "build")


@nox.session
def check(session: nox.Session) -> None:
    """Perform basic checks on the generated site."""
    _install_locked(session)
    session.run("nikola", "build")
    session.run(
        "nikola",
        "check",
        "--check-files",
        "--find-sources",
    )


@nox.session
def check_thoroughly(session) -> None:
    """
    Perform extensive checks on the generated site, including remote links.

    This check includes some expected failures. For example, the
    --check-links option fails due to `url('None')` showing up in the
    generated output for affiliates/index.html.
    """
    _install_locked(session)
    session.run("nikola", "build")
    session.run(
        "nikola",
        "check",
        "--check-files",
        "--find-sources",
        "--check-links",
        "--remote",
    )


@nox.session
def clean(session) -> None:
    """Remove output files."""
    _install_locked(session)
    session.run("nikola", "clean")


@nox.session(venv_backend="none")
def lock(session: nox.Session) -> None:
    """Upgrade the dependencies pinned in ``uv.lock`` to their newest versions."""
    session.run("uv", "lock", "--upgrade", *session.posargs, external=True)


@nox.session(venv_backend="none")
def validate_lockfile(session: nox.Session) -> None:
    """
    Ensure that ``uv.lock`` is consistent with ``pyproject.toml``.

    Fails if ``uv.lock`` is out of date; run ``nox -s lock`` (or
    ``uv lock``) and commit the updated ``uv.lock`` to fix it.
    """
    session.run("uv", "lock", "--check", external=True)
