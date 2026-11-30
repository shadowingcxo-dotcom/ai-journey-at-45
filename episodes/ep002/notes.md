# EP002 · Representing a support ticket in Python

The example ticket contains a title, an error message, and a fictional reporter ID. The reporter ID identifies the person who reported the issue. A report about missing permissions is a troubleshooting clue.

The assistant supplied the example dictionary and the import. The learner identified the title key and wrote the line that passes its value to the existing title validator and prints the result.

Running `python3 -m episodes.ep002.ticket_demo` from the project root printed `无法打开报表` (“Unable to open the report”) with the outer whitespace removed.

The next exercise is to choose the required fields and handle a ticket with a missing or blank field.
