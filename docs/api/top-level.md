<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="vitruv"></a>

## vitruv

<a id="vitruv.info"></a>

### vitruv.info()

Format diagnostic information on package and platform.

<a id="module-vitruv.cli"></a>

<a id="command-line"></a>

## Command Line

Command-line interface for the vitruv package.

Defines commands available via python -m vitruv or vitruv if installed as a script.

<a id="commands"></a>

### Commands

info : Display diagnostic information.
boundaries check : Check the boundaries between the tools of a boundary table.

> **See also**
>
> `typer.Typer`
> : Library for building CLI applications: [https://typer.tiangolo.com/](https://typer.tiangolo.com/)

<a id="vitruv.cli.EXIT_PASS"></a>

### vitruv.cli.EXIT_PASS *= 0*

Exit status when no finding is reported.

<a id="vitruv.cli.EXIT_FINDINGS"></a>

### vitruv.cli.EXIT_FINDINGS *= 1*

Exit status when at least one finding is reported.

<a id="vitruv.cli.EXIT_ERROR"></a>

### vitruv.cli.EXIT_ERROR *= 2*

Exit status when the check cannot run.

<a id="vitruv.cli.cli_info"></a>

### vitruv.cli.cli_info()

Display version and platform diagnostics.

<a id="vitruv.cli.cli_boundaries_check"></a>

### vitruv.cli.cli_boundaries_check(table=<typer.models.OptionInfo object>, workspace=<typer.models.OptionInfo object>, tool=<typer.models.OptionInfo object>, output_format=<typer.models.OptionInfo object>, output=<typer.models.OptionInfo object>)

Check the boundaries between the tools of a boundary table.

The exit status is 0 when no finding is reported, 1 when one is, and 2 when the check cannot
run: an unreadable or invalid table, a tool absent from the table or from the workspace, or an
unreadable published file.

<a id="vitruv.cli.main_callback"></a>

### vitruv.cli.main_callback(version=<typer.models.OptionInfo object>)

Root command for the package command-line interface.
