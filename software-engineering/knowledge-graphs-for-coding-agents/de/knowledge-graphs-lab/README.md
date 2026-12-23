# Project memory lab

AI-generated for personal study. It may contain errors. Verify original sources before citing or relying on it. No warranty or liability for use or citation to the extent allowed by law. Mandatory liability remains unaffected. See [MIT License](LICENSE).

The fixtures model one contract per project. These are invented examples. A project parameter limits the query, while the filesystem still contains all the data. Use a disposable working directory with no customer data or credentials. Nothing here sets up a production access boundary.

## Start here

Use Node.js 24.19.0 or a later 24.x release. There are no npm dependencies. Run these commands in this directory.

```sh
node --version
node --test test.ts
export KG_DATA="$(mktemp -d)"
node cli.ts build nord n17
node cli.ts impact nord n17 ready.v1
node cli.ts impact nord n18 ready.v1
node cli.ts build nord n18
node cli.ts impact nord n18 ready.v1
node cli.ts demo
```

Look for partial, stale and listed in order. The demo builds Nord n18, Park p4 and Atelier a3. Compare the two ADR-8 bodies with the shared R7.v2 rule. Check that the local build in Atelier uses R2.v1. Rule R9 is only a proposal.

```sh
node cli.ts build nord n19
node cli.ts impact nord n18 ready.v1
node cli.ts impact nord n19 ready.v1
```

The previous reader gets stale. The latest one shows mailer instead of printer. Only one head is retained. The demo intentionally refuses to rewind the same database. Set KG_DATA to a fresh temporary directory to repeat. Remove your disposable directories after the exercise.

## Connect a local client

Run this in a fresh lab copy on the host running OpenCode. Start at the lab root with no inherited KG_DATA for both commands and the agent. Check the effective Node executable on that host.

```sh
unset KG_DATA
node cli.ts build nord n18
node cli.ts impact nord n18 ready.v1
opencode mcp add memory -- node server.ts nord n18
opencode mcp list
```

This changes the lab project's OpenCode configuration. Verify the destination before confirming. See [configuration](examples/opencode.json) and [suggested trigger](examples/AGENTS.md). Use one registration method. Do not copy over existing project files. A connection only shows tool availability. Use the planning exercise in chapter 13 to check actual invocation and the resulting plan. Check your client's tool name if it differs from memory_impact.

The TypeScript server implements a minimal newline-delimited stdio subset. It pins the project and revision at startup. The input is a single contract ID. Data is read from the snapshot with a source fingerprint check. A missing database is an error. A declaration is evidence of registration, never proof that a device passed its tests. The configured cap is twelve rows. Treat partial, stale, truncated, unknown or missing evidence as a reason to check primary sources.

## Optional container exercise

```sh
docker compose config --quiet
docker compose build
docker compose run --rm memory node --test test.ts
docker compose run --rm memory
```

The build needs the Node base image. The job runs offline with a named volume and a temporary directory. Rebuild after editing fixtures. Only Compose validation was performed for this edition. The image and volume lifecycle need a local Docker Engine.

## Explorer and scope

Run `node export.ts` to replace the adjacent HTML using the bundled examples. It embeds all five snapshots in plain text. The layout assumes one or two readers per snapshot. Only use the supplied fictional fixtures. The exporter reads source files directly and does not consult the active SQLite head.

The extractor reads curated JSON only. A real system needs authenticated project selection, source-specific importers, durable approval records, access enforcement, a reconciliation job, safe handling of concurrent source changes, monitoring and recovery. No provider, repository, daemon or cloud service is contacted by the direct Node tests.
