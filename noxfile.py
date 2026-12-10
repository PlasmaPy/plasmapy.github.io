import nox

# Sessions delegate environment management to uv and the project's
# ``uv.lock`` file, so Nox does not need to create its own venvs.
nox.options.default_venv_backend = "none"


def _install(session: nox.Session) -> None:
    """Install the locked environment from ``uv.lock``."""
    session.run("uv", "sync", "--locked", "--no-progress")


def _nikola(session: nox.Session, *args: str) -> None:
    session.run("uv", "run", "--locked", "--no-sync", "nikola", *args)


@nox.session
def build(session) -> None:
    """Build the site with Nikola."""
    _install(session)
    _nikola(session, "build")


@nox.session
def check(session) -> None:
    """Perform basic checks on the generated site."""
    _install(session)
    _nikola(session, "build")
    _nikola(
        session,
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
    _install(session)
    _nikola(session, "build")
    _nikola(
        session,
        "check",
        "--check-files",
        "--find-sources",
        "--check-links",
        "--remote",
    )


@nox.session
def clean(session) -> None:
    """Remove output files."""
    _install(session)
    _nikola(session, "clean")
