# EP004 · Importing JSON and isolating invalid records

`json.load()` reads the fixture into a Python list of dictionaries. The importer reuses the EP003 reporter ID validator and puts invalid records in a separate list so valid tickets can continue through the workflow.

The assistant wrote and ran the example. The learner explained how JSON becomes a Python list and confirmed how a separate list isolates rejected records.

## Steps to reproduce

1. Open [the synthetic ticket file](tickets.json) and confirm that the second ticket is missing `reporter_id`.
2. From the repository root, run `python3 -m episodes.ep004.import_tickets`.
3. Verify that three records are loaded and two are valid. The second ticket, “The export button does not respond,” is listed separately because it lacks a valid reporter ID.
