# Does mentioning a step mean the software performs it?

Imagine a writing workshop. A drafting tool can suggest that an editor publish a paper. A different drafting tool issues a direct instruction to publish. The same verb appears in both descriptions. Only one belongs in a list of direct calls.

This exercise uses the [local review assistant](atlas_assist/README.md) in this fork. The question is how to represent the evidence accurately before checking a workflow.

## Read the example

In the [example and review rules](atlas_assist/domain.py), the record named `draft` lists `publish` as a direct call. The publish record has `disable-model-invocation` set to true and `allow_implicit_invocation` set to false. Together those settings reserve the decision for a person.

Run the demonstration from the repository root with Python 3.10 or later.

```sh
python3 -ISB atlas_assist/assist.py demo
```

The result identifies skill 1, call 1, with the reason `human_only`. Read both positions from one. The finding concerns the proposed call. It supplies no evidence that a paper was published.

If the source merely advises a person to publish, leave that recommendation out of the call list. If the source actually directs the tool to publish, retain the call and report the conflict. Removing a genuine instruction to obtain a clean report would misrepresent the source.

## Try three variations

1. An editor starts a human-only step that directly calls a model-callable spelling check. Does the earlier finding still apply?
2. The drafting tool calls a spelling check absent from the inventory. Can you conclude that the check is unavailable everywhere?
3. Two distinct model-callable steps each call the other. A second record then appears under one of their names. Can the disappearance of a reported cycle demonstrate that the workflow was repaired?

## Worked answers

1. The direction matters. The target is model-callable, so this call is consistent with the supplied modes.
2. The result is `outside_inventory`. Obtain the missing record before drawing conclusions about the target. An incomplete inventory cannot settle its status.
3. A cycle is possible in the original pair. The duplicate makes the name ambiguous. The checker omits ambiguous records from the graph it examines. Resolve the identity and check again. A cycle also needs a separate review of its stopping condition before predicting what happens in practice.

Inspect the [four focused tests](atlas_assist/check_domain.py) and compare the reasons with your answers. The checker analyses the records supplied to it. A reviewer still has to establish whether those records describe the actual instructions faithfully.
