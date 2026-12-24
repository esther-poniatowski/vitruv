<a id="boundaries"></a>

# Boundaries

<a id="module-vitruv.boundaries.checks"></a>

<a id="checks"></a>

## Checks

The rules that keep the boundaries between tools, and their check against a boundary table.

The rules restate three drivers of the decision on tool roles. Under *declared reads*, a tool reads
only its own files, files fixed by a widely accepted convention, and the published contracts of the
tools that it declares as dependencies. Under *owner implementations*, a tool parses, validates or
serializes a format of another tool only through an implementation published by the owner. Under
*agnostic tools*, no output, schema, message or test of a tool names a tool that depends on it, a
renderer, a consumer, or an internal module of another tool. The specification is
docs/guide/boundaries.md.

<a id="vitruv.boundaries.checks.BoundaryInputError"></a>

### *exception* vitruv.boundaries.checks.BoundaryInputError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A folder or a file named by the table that the workspace does not hold.

<a id="vitruv.boundaries.checks.Finding"></a>

### *class* vitruv.boundaries.checks.Finding(rule, tool, path, discriminator, message, position=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One violation of a rule of boundaries.

<a id="vitruv.boundaries.checks.Finding.rule"></a>

#### rule *: [Rule](#vitruv.boundaries.checks.Rule)*

The rule broken.

<a id="vitruv.boundaries.checks.Finding.tool"></a>

#### tool *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The tool that breaks it.

<a id="vitruv.boundaries.checks.Finding.path"></a>

#### path *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The path of the file, relative to the workspace, or the folder of the tool ending with /.

<a id="vitruv.boundaries.checks.Finding.discriminator"></a>

#### discriminator *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The offending content, such as a marker, a path, a module or a format.

<a id="vitruv.boundaries.checks.Finding.message"></a>

#### message *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

The explanation.

<a id="vitruv.boundaries.checks.Finding.position"></a>

#### position *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int), [int](https://docs.python.org/3/builtins/functions.html#int)] | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

The line and the column of the offending text, None for a whole file or folder.

<a id="vitruv.boundaries.checks.RULES"></a>

### vitruv.boundaries.checks.RULES *= (Rule(identifier='reads/undeclared-format', driver='declared reads', description='A tool holds a marker of a format of another tool, without declaring that it uses the format.'), Rule(identifier='reads/sibling-path', driver='declared reads', description='A tool reaches the folder of another tool by a relative path, as a sibling clone.'), Rule(identifier='reads/undeclared-dependency', driver='declared reads', description='A tool imports a package of another tool that it does not declare as a dependency.'), Rule(identifier='implementations/undeclared-owner', driver='owner implementations', description='A tool uses a format through an implementation that is not the published interface of a declared owner.'), Rule(identifier='implementations/unused-owner-implementation', driver='owner implementations', description='A tool declares that it uses a format through an implementation of its owner, and never imports or names that implementation.'), Rule(identifier='implementations/copied-file', driver='owner implementations', description='A tool holds a copy of a file that another tool publishes, or a schema under its $id.'), Rule(identifier='implementations/foreign-namespace', driver='owner implementations', description='A tool names a contract in the namespace of another tool, which that tool does not own.'), Rule(identifier='agnostic/dependent-name', driver='agnostic tools', description='A tool names a tool that depends on it.'), Rule(identifier='agnostic/entity-name', driver='agnostic tools', description='A tool names a consumer, a renderer or a layout that it may not know.'), Rule(identifier='agnostic/internal-import', driver='agnostic tools', description='A tool imports a module of another tool outside its public interface.'))*

Every rule of boundaries, in the order of the specification.

<a id="vitruv.boundaries.checks.Rule"></a>

### *class* vitruv.boundaries.checks.Rule(identifier, driver, description)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A rule of boundaries: its identifier, the driver that it states, and its description.

<a id="vitruv.boundaries.checks.Rule.identifier"></a>

#### identifier *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.checks.Rule.driver"></a>

#### driver *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.checks.Rule.description"></a>

#### description *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.checks.check_tools"></a>

### vitruv.boundaries.checks.check_tools(table, workspace, only=None)

Check the rules of boundaries on the tools of a table, or on one of them.

* **Parameters:**
  * **table** ([*Table*](#vitruv.boundaries.table.Table)) – The boundary table of the set of tools.
  * **workspace** (*Path*) – The folder holding every tool, against which the paths of the table resolve.
  * **only** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* *optional*) – The name of the one tool to check; every tool of the table by default.
* **Returns:**
  The findings, tool by tool in the order of the table, then file by file.
* **Return type:**
  [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[Finding](#vitruv.boundaries.checks.Finding)]
* **Raises:**
  [**BoundaryInputError**](#vitruv.boundaries.checks.BoundaryInputError) – If a checked tool has no folder in the workspace, or a published file cannot be read.

<a id="vitruv.boundaries.checks.rules_of"></a>

### vitruv.boundaries.checks.rules_of(findings)

Count the findings of each rule, in the order of RULES.

<a id="module-vitruv.boundaries.sarif"></a>

<a id="sarif"></a>

## Sarif

The report of a check of boundaries: a findings log in the profile of Elenchos, or text lines.

Each finding is located at a file of a tool, relative to the workspace, with the line and the
column of its offending text, or at the folder of a tool when it concerns the declarations of the
tool. The discriminator is the offending content, so that two findings of one rule in one file
keep distinct identities.

<a id="vitruv.boundaries.sarif.TOOL"></a>

### vitruv.boundaries.sarif.TOOL *= 'vitruv'*

Driver name of the log.

<a id="vitruv.boundaries.sarif.sarif_log"></a>

### vitruv.boundaries.sarif.sarif_log(findings, stopped=None)

Write the findings log of a check of boundaries.

* **Parameters:**
  * **findings** (*Sequence* *[*[*Finding*](#vitruv.boundaries.checks.Finding) *]*) – The findings of the check.
  * **stopped** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* *optional*) – Why the check could not run; the log then holds a failed run without results.

<a id="vitruv.boundaries.sarif.text_lines"></a>

### vitruv.boundaries.sarif.text_lines(findings)

Write one line per finding, then the count of findings.

### Examples

```pycon
>>> from .checks import SIBLING_PATH
>>> text_lines([Finding(SIBLING_PATH, "a", "a/t.py", "../b", "a reaches b", (3, 5))])
['a/t.py:3:5: reads/sibling-path: a reaches b', '1 findings']
```

<a id="module-vitruv.boundaries.scan"></a>

<a id="scan"></a>

## Scan

The files of a tool that the rules of boundaries read, with their text.

The scan takes the files that Git tracks in the folder of the tool, or every file when the folder
is no Git working tree, such as an exported state of a past commit. It leaves out the files that
the table excludes, binary files, and files larger than MAX_BYTES.

<a id="vitruv.boundaries.scan.MAX_BYTES"></a>

### vitruv.boundaries.scan.MAX_BYTES *= 2000000*

Size above which a file is not read; a generated or vendored file is that large.

<a id="vitruv.boundaries.scan.glob_pattern"></a>

### vitruv.boundaries.scan.glob_pattern(glob)

Return the regular expression of a glob over POSIX paths relative to the folder of a tool.

\*\*/ matches any number of folders, \*\* any text, \* any text without /, and ? one
character other than /. A glob without / matches a name in any folder.

### Examples

```pycon
>>> bool(glob_pattern("docs/**").fullmatch("docs/a/b.md"))
True
>>> bool(glob_pattern("**/*.md").fullmatch("README.md"))
True
>>> bool(glob_pattern("*.md").fullmatch("a/b.md"))
True
```

<a id="vitruv.boundaries.scan.SourceFile"></a>

### *class* vitruv.boundaries.scan.SourceFile(path, text, \_starts=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One scanned file: its path relative to the workspace, and its text.

<a id="vitruv.boundaries.scan.SourceFile.path"></a>

#### path *: [PurePosixPath](https://docs.python.org/3/library/pathlib.html#pathlib.PurePosixPath)*

<a id="vitruv.boundaries.scan.SourceFile.text"></a>

#### text *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.scan.SourceFile.position"></a>

#### position(offset)

Return the line and the column, from 1, of a character offset of the text.

<a id="vitruv.boundaries.scan.scan"></a>

### vitruv.boundaries.scan.scan(workspace, folder, exclude, include=())

Yield the text files of the tool at folder, below the workspace, in sorted order.

* **Parameters:**
  * **workspace** (*Path*) – The folder holding every tool of the table.
  * **folder** (*PurePosixPath*) – The folder of the tool, relative to the workspace.
  * **exclude** (*Sequence* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Globs of the files left out, relative to the folder of the tool.
  * **include** (*Sequence* *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]* *,* *default* *(* *)*) – Globs of the files kept, relative to the folder of the tool; every file when empty.

<a id="module-vitruv.boundaries.table"></a>

<a id="table"></a>

## Table

Reading of a boundary table, the format vitruv:boundaries@1.

The analyst who checks a set of tools writes the table: each tool with its folder in the workspace,
its names, its dependencies, its public interface, the formats that it owns and the formats of other
tools that it uses, and the entities that no tool may name. The tools themselves declare nothing for
Vitruv. The schema of the table is vitruv/schemas/boundaries.v1.schema.json.

<a id="vitruv.boundaries.table.TABLE_FORMAT"></a>

### vitruv.boundaries.table.TABLE_FORMAT *= 'vitruv:boundaries@1'*

Contract identifier of a boundary table.

<a id="vitruv.boundaries.table.DEFAULT_EXCLUDE"></a>

### vitruv.boundaries.table.DEFAULT_EXCLUDE *= ('docs/\*\*', '\*\*/\*.md', '\*\*/\*.rst', 'LICENSE\*', 'CITATION.cff', '.github/\*\*', '.vscode/\*\*', '\*.code-workspace', '\*\*/pyproject.toml', '\*\*/package.json', '\*\*/tsconfig\*.json', 'environment.yml', 'conda.recipe/\*\*', '.gitignore', '.gitattributes', '.gitmessage')*

its documentation and its development
configuration, which hold no output, schema, message or test of the tool.

* **Type:**
  The files of a tool outside the scan by default

<a id="vitruv.boundaries.table.TableError"></a>

### *exception* vitruv.boundaries.table.TableError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

A boundary table that cannot be read, breaks its schema, or names what it lacks.

<a id="vitruv.boundaries.table.OwnedFormat"></a>

### *class* vitruv.boundaries.table.OwnedFormat(identifier, owner, markers=(), files=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A format owned by one tool: the literals that reveal it, and the files that publish it.

<a id="vitruv.boundaries.table.OwnedFormat.identifier"></a>

#### identifier *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.table.OwnedFormat.owner"></a>

#### owner *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.table.OwnedFormat.markers"></a>

#### markers *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="vitruv.boundaries.table.OwnedFormat.files"></a>

#### files *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="vitruv.boundaries.table.Tool"></a>

### *class* vitruv.boundaries.table.Tool(name, path, names, depends_on, packages, interfaces, formats, uses, exclude, include=())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

One tool of the set, as the table declares it.

<a id="vitruv.boundaries.table.Tool.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.table.Tool.path"></a>

#### path *: [PurePosixPath](https://docs.python.org/3/library/pathlib.html#pathlib.PurePosixPath)*

<a id="vitruv.boundaries.table.Tool.names"></a>

#### names *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Tool.depends_on"></a>

#### depends_on *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Tool.packages"></a>

#### packages *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Tool.interfaces"></a>

#### interfaces *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Tool.formats"></a>

#### formats *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[OwnedFormat](#vitruv.boundaries.table.OwnedFormat), ...]*

<a id="vitruv.boundaries.table.Tool.uses"></a>

#### uses *: [Mapping](https://docs.python.org/3/library/typing.html#typing.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [str](https://docs.python.org/3/builtins/stdtypes.html#str)]*

<a id="vitruv.boundaries.table.Tool.exclude"></a>

#### exclude *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Tool.include"></a>

#### include *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ()*

<a id="vitruv.boundaries.table.Entity"></a>

### *class* vitruv.boundaries.table.Entity(name, markers, known_by=frozenset({}))

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A consumer, renderer or layout that no tool may name, except the tools that know it.

<a id="vitruv.boundaries.table.Entity.name"></a>

#### name *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

<a id="vitruv.boundaries.table.Entity.markers"></a>

#### markers *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]*

<a id="vitruv.boundaries.table.Entity.known_by"></a>

#### known_by *: [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[str](https://docs.python.org/3/builtins/stdtypes.html#str)]* *= frozenset({})*

<a id="vitruv.boundaries.table.Table"></a>

### *class* vitruv.boundaries.table.Table(tools, entities=(), formats=<factory>)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A checked boundary table.

<a id="vitruv.boundaries.table.Table.tools"></a>

#### tools *: [Mapping](https://docs.python.org/3/library/typing.html#typing.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [Tool](#vitruv.boundaries.table.Tool)]*

<a id="vitruv.boundaries.table.Table.entities"></a>

#### entities *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[Entity](#vitruv.boundaries.table.Entity), ...]* *= ()*

<a id="vitruv.boundaries.table.Table.formats"></a>

#### formats *: [Mapping](https://docs.python.org/3/library/typing.html#typing.Mapping)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), [OwnedFormat](#vitruv.boundaries.table.OwnedFormat)]*

<a id="vitruv.boundaries.table.Table.dependents"></a>

#### dependents(name)

Return the tools that declare the tool name as a dependency, in the order of the table,
except those that it declares as dependencies itself, which it may name.

<a id="vitruv.boundaries.table.load_table"></a>

### vitruv.boundaries.table.load_table(path)

Read and check a boundary table.

* **Parameters:**
  **path** (*Path*) – The YAML file of the table.
* **Returns:**
  The tools, their formats and the entities of the table.
* **Return type:**
  [Table](#vitruv.boundaries.table.Table)
* **Raises:**
  [**TableError**](#vitruv.boundaries.table.TableError) – If the file cannot be read, breaks the schema vitruv:boundaries@1, declares one format
      under two owners, or names a tool or a format that it does not declare.
