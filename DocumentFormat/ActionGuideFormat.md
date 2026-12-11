# Action guide format

Use this format when creating or editing instructions that an agent executes. It applies to procedural content in roles, workflows, commands, tools, extensions, setup and templates, regardless of location. This is an authoring standard, not a required production read.

## Sequential execution

Use `- Step 1:`, `- Step 2:` and so on only when a procedure or branch contains two or more actions that must execute in order. For a single action, use an ordinary bullet without a step label. Restart numbering for each independent multi-step procedure or nested branch. Keep existing section headings and link targets when editing. Ordinary unordered bullets remain appropriate for constraints, responsibilities, descriptions, parameter definitions and requirements without execution order.

## Conditions

Use bold labels `**If:**`, `**Else if:**` and `**Else:**` on separate lines, followed by an ordinary bullet for a single action or numbered steps for a multi-step sequence. An If/Else if/Else chain selects only the first matching branch. Use separate If blocks for independent conditions that can both apply. Do not introduce a fallback or make independent conditions exclusive unless the workflow requires it. Indent nested branches and steps under the parent step; resume its numbering after the branch.

```markdown
- Step 1: Read the result.
- Step 2: Check the observed state.

  **If:** Condition A
  - Perform action A.

  **Else if:** Condition B
  - Step 1: Perform action B.
  - Step 2: Verify action B.

  **Else:**
  - Perform the fallback.

- Step 3: Continue with the next action.
```

## Iteration and control

Use `**For each:**` for iteration and `**While:**` for conditional repetition, with an indented or scoped single action or multi-step sequence. State any existing exit condition. Use explicit Return, Continue, Wait and Stop instructions, naming the existing target or resume trigger when applicable. Do not invent retries, waits, loops or approval gates.

```markdown
**For each:** Assignment ID
- Step 1: Retrieve spawn parameters.
- Step 2: Spawn the agent.
- Step 3: Register the agent.
```

## Agent-facing tool guides

Write only instructions the agent needs to execute: prerequisites, invocation, input fields, required use of returned values, and actionable failure handling. Omit internal algorithms, storage implementation, migration details, output inventories not used by the caller, and no-op success instructions. Workflow CLI tools return a single string field NextAction. Execute that instruction; for a generic completion instruction resume the invoking guide. Nonzero exit means failure. Retain structured output only for machine-readable utility contracts. Include only caller-needed data inside NextAction. Use plain text with labeled values and indented lists; do not serialize another JSON object or array into the string. Preserve exact messages, IDs, paths and input parameter names. Remove duplicated continuation steps and output-field references from calling guides; preserve independent requirements and failure safeguards.

## Preserve behavior

Separate execution order from conditions without changing action order, authority, dependencies, links, approval boundaries, recovery or verification. Keep conditional reads selective. Do not repeat a procedure already defined in its authoritative guide. Preserve code blocks, examples, schemas and data tables. Flag genuinely ambiguous behavior for clarification instead of inventing a decision. Review the resulting control flow and link targets during maintenance; no separate formatting validator is required.
