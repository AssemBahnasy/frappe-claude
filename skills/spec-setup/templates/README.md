# Templates for an app's `.claude/`

Method version: **spec-driven 2026-12-13**

`claude/` is copied into `<bench>/apps/<app>/.claude/` by the `spec-setup` skill, keeping this layout.

```
claude/                       → <app>/.claude/
├── README.md                 the index, the order of work, the docs rule
├── prds/
│   ├── README.md             index and rules of PRDs
│   ├── _template.md
│   └── open-questions/
│       ├── README.md         index of topic files, next free number
│       ├── _topic.md         template of a topic file
│       └── closed.md         answered questions, grouped by topic
├── tdrs/
│   ├── README.md             index, the "Is it a TDR?" test, rules
│   └── _template.md
├── engineering/
│   ├── README.md
│   ├── architecture.md       the target map of modules and packages
│   └── data-model/
│       └── README.md         index of the ERD: overview, one file per module, locks
└── tasks/
    ├── README.md             index, statuses, readiness gate, rules
    └── _template.md
```

Placeholders: `<app>`, `<date>`, `<method>` (the version line above).
