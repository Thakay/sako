# Tasks

Marks: `[ ]` not started, `[~]` in progress, `[x]` done. Rules are in CLAUDE.md.

## [ ] add-greeting

The tool gains a `greet NAME` command.

Needs: nothing

Done when:
- `greet Ada` prints `Hello, Ada!`
- a unit test covers it

## [ ] config-file

The tool reads defaults from `tool.ini`.

Needs: nothing

Done when:
- a missing file is not an error
- a unit test covers both cases

## [ ] json-output

`greet --json` prints a JSON object.

Needs: add-greeting

Done when:
- output parses as JSON with the key `greeting`
