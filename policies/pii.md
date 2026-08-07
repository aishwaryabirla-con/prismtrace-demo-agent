# PII handling

Account numbers are truncated to the last four digits before entering a prompt.
Full numbers never leave the account service. Prompts and completions are
retained for 30 days for debugging, then deleted.
