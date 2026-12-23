# Knowledge Graphs for Coding Agents · Evidence and scope

**AI-generated for personal reading. This text can contain errors. Before citing, check the original work directly. No warranty or liability for use or citation to the extent allowed by applicable law. Mandatory liability remains unaffected.** See the MIT License in the package root.

Documentation reviewed for the edition of 21 December 2026. Manuals marked current or latest may change. The PDF links each reference at its point of use. Research papers explain methods and give no assurance of savings here. The project examples, names, architecture profiles, policies, target times, prices and results of the numerical exercises are fictional. All diagrams were drawn for this edition.

## What was checked

The lab ran under Node.js 24.19.0 using built-in type stripping and SQLite. Seven tests cover partial and stale state, approved profiles, isolated decisions, leading zeros, MCP messages, failed transactions, replacement and policy changes. The example uses explicit manifests. It does not derive arbitrary repository graphs or perform production authorization.

OpenCode 2.1.4 connected to the local stdio server with one tool in an isolated configuration. Tool calls were separately exercised by the tests. The local Paseo CLI reported 0.21.5. No live model-driven Paseo task, cloud deployment, or hardware benchmark was run. Docker Compose configuration validation passed. The Docker Engine was unavailable for image and runtime testing. SQL outside the lab, the cache sketch and cloud diagrams are teaching examples.

The explorer was checked by switching revisions and projects, following the printer evidence, changing the wire type and resetting. The HTML embeds all examples. The cost script checks the sensitivity of the chapter 17 example to changes in review time.

[Reading index and chapter links](knowledge-graphs-navigation.json) · Reading index 119–120 · Sources 121–124 · Notice and license 125

## Primary sources and papers

### Chapter 3 · Graph definitions

- [Hogan et al. — Knowledge Graphs](https://arxiv.org/abs/2003.02320)

### Chapter 4 · Identity and constraints

- [Git — git diff, rename detection](https://git-scm.com/docs/git-diff)
- [Neo4j — Cypher MATCH](https://neo4j.com/docs/cypher-manual/current/clauses/match/)
- [W3C — RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf11-concepts/)
- [W3C — SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/)
- [W3C — Shapes Constraint Language (SHACL)](https://www.w3.org/TR/shacl/)

### Chapter 5 · Paths and recursion

- [PostgreSQL — WITH queries, recursive evaluation](https://www.postgresql.org/docs/current/queries-with.html)

### Chapter 6 · Provenance

- [W3C — PROV-DM, the PROV Data Model](https://www.w3.org/TR/prov-dm/)

### Chapter 9 · Synchronization

- [GitHub — Validating webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [GitHub — Best practices for using webhooks](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks)

### Chapter 10 · Retrieval methods

- [PostgreSQL — Introduction to full text search](https://www.postgresql.org/docs/current/textsearch-intro.html)
- [pgvector contributors — distance operators, approximate search and filtering](https://github.com/pgvector/pgvector)
- [Lewis et al. — Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Edge et al. — From Local to Global, a Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130)

### Chapter 11 · Local runtime

- [Node.js 24 — Modules, TypeScript support](https://nodejs.org/docs/latest-v24.x/api/typescript.html)
- [Node.js — SQLite API](https://nodejs.org/api/sqlite.html)

### Chapter 12 · Tool protocol

- [Model Context Protocol 2025-11-25 — Lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)
- [Model Context Protocol 2025-11-25 — Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)
- [OWASP — LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

### Chapter 13 · Agent integration

- [Paseo — OpenCode provider and supported versions](https://paseo.sh/docs/providers/opencode)
- [OpenCode — MCP servers, version 2 configuration](https://opencode.ai/docs/mcp-servers/)
- [OpenCode — Rules and project instructions](https://opencode.ai/docs/instructions/)
- [Paseo — Worktrees](https://paseo.sh/docs/worktrees)
- [Git — git worktree](https://git-scm.com/docs/git-worktree)

### Chapter 14 · Access boundaries

- [Model Context Protocol 2025-11-25 — Security Best Practices](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices)
- [PostgreSQL — Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

### Chapter 15 · Hosting

- [Neo4j — Aura documentation](https://neo4j.com/docs/aura/)
- [Amazon Web Services — Amazon RDS automated backups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html)
- [Neo4j — Aura backup, restore and export](https://neo4j.com/docs/aura/managing-instances/backup-restore-export/)
- [PostgreSQL — SSL support in libpq](https://www.postgresql.org/docs/current/libpq-ssl.html)

### Chapter 16 · Self-hosting and recovery

- [Paseo — Running the daemon](https://paseo.sh/docs/server/running-the-daemon)
- [Tailscale — Grants](https://tailscale.com/docs/features/access-control/grants)
- [Docker — Port publishing and mapping](https://docs.docker.com/engine/network/port-publishing/)
- [Docker — Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker — Rootless mode](https://docs.docker.com/engine/security/rootless/)
- [PostgreSQL — SQL dump](https://www.postgresql.org/docs/current/backup-dump.html)
- [PostgreSQL — Continuous archiving and point-in-time recovery](https://www.postgresql.org/docs/current/continuous-archiving.html)
