# Templates for an app's `.claude/`

Method version: **spec-driven 2026-12-13.2**

`claude/` is copied into `<bench>/apps/<app>/.claude/` by the `spec-setup` skill, keeping this layout: the app's own
scope. A module given a scope of its own gets `module/README.md` as its `README.md`, and the four folders of `claude/`
beside it, in `.claude/<module_folder>/` (`rules/spec-driven.md`, Scopes).

```
claude/                       → <app>/.claude/
├── README.md                 the index, the order of work, the scopes table and IDs, the docs rule
├── prds/
│   ├── README.md             index and rules of PRDs, next free number
│   ├── _template.md
│   └── open-questions/
│       ├── README.md         index of topic files, next free number
│       ├── _topic.md         template of a topic file
│       └── closed.md         answered questions, grouped by topic
├── tdrs/
│   ├── README.md             index, the "Is it a TDR?" test, rules, next free number
│   └── _template.md
├── engineering/
│   ├── README.md
│   ├── architecture.md       the target map of modules and packages
│   └── data-model/
│       └── README.md         index of the ERD: overview, one file per module, locks
└── tasks/
    ├── README.md             index, statuses, readiness gate, rules, next free number
    └── _template.md

module/README.md              → <app>/.claude/<module_folder>/README.md, with claude/'s four folders beside it
```

Placeholders:

| Placeholder | Becomes |
|---|---|
| `<app>` | The app's name |
| `<scope>` | The scope's name: the app's, or the module's (`Fleet Trips`) |
| `<module_folder>` | The module's code folder (`fleet_trips`) |
| `<Module>` | A module's name, one row each in the scopes table |
| `<PFX>` | The scope's prefix: three capital letters, never the start of one of the app's naming series |
| `<date>` | Today |
| `<method>` | The version line above |
