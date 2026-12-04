# Review helpers

These files run a graded review as `docs/workflow.md` "Running a graded review"
describes. Each field a user fills is written `{{NAME}}`, and the scripts refuse
to write while one is left.

- `prepare_review.py` freezes the subject of a statement review of a separate
  Lean formalization and writes its assignment from a template.
- `fill_template.py` fills the reviewer's instructions and the grader's task.
- `file_record.py` gives a returned report and grade their page metadata.
- `templates/assignment_statement_fidelity.md` and
  `templates/assignment_second_cycle.md` are the assignments;
  `templates/reviewer_prompt.md` is the reviewer's operating instructions;
  `templates/grader_task_statement_fidelity.md` and
  `templates/grader_task_second_cycle.md` are the matching grader's tasks.
