# EP005 · A ticket import command with a validation-only mode

`argparse` reads the input path and the optional `--validate-only` flag. The program loads that JSON file and reuses the EP004 ticket partitioning logic.

From the repository root:

```bash
python3 -m episodes.ep005.import_tickets episodes/ep004/tickets.json --validate-only
```

The learner ran the first version and saw it echo the input path. After the assistant added the validation and import branches, the learner ran validation-only mode and saw two valid tickets and one rejected ticket.

The assistant checked that validation-only mode created no output file even when an output path was provided. The import mode, which requires `--output`, wrote only the two accepted tickets to a new file. A second import to the same path did not overwrite it.

A CLI (Command Line Interface) can be invoked by a person in a terminal or automatically by another program. The same validation code can also be exposed through a function or an HTTP API (Application Programming Interface).
