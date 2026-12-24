# Stage labels

Each open issue's stage label says where it stands and what happens next. `plan-issue`, `build`, `handover`, `/ship-issue`, `/merge`'s conflict fixes, `draft-issue` and `setup-project` all change it through one script, [stage.py](stage.py), so the rules are in one place and tested. Never add or remove a `stage:` label any other way.

| Label | The issue is |
| --- | --- |
| none | waiting for a plan |
| `stage:planned` | planned, ready to build |
| `stage:building` | being built or revised, including a build that stopped part-way |
| `stage:needs-you` | handed over, with items under Needs you |
| `stage:in-review` | handed over, ready for review, or folded into its parent's branch |

Parents have none, because they hold no work of their own. A closed issue keeps its last label.

## Run the script

From inside the project, so `gh` picks up its repo. The script is beside this file, so from a skill's folder it's `../ship-issue/stage.py`. Give its absolute path.

```sh
python3 <path to stage.py> set <N> <planned | building | needs-you | in-review>
python3 <path to stage.py> clear <N>        # only for an issue that became a parent
python3 <path to stage.py> create-labels    # only from setup-project
```

**It refuses, or `gh` fails:** report what it said, and carry on with the skill. Never edit the label by hand to get round it, because a refusal means the issue isn't where the skill thinks it is. It undoes nothing: a posted plan stays posted, and a published branch stays published.
