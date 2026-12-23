# How Zero-Knowledge Proofs Work

German edition · [Book](../zero-knowledge-proofs.pdf) · [Offline lab](../zero-knowledge-proofs-lab.html) · [Manuscript](zero-knowledge-proofs.txt)

> **AI-generated for personal study.** The text, references and calculations may contain mistakes. Check the original publications before citing. To the extent permitted by law, no warranty or liability is assumed for use, reliance or citation. Mandatory legal rights remain unaffected. The MIT License applies to the original material. Third-party works retain their own terms.

[Reading index and chapter links](zero-knowledge-proofs-navigation.json) · Reading index 69 · Sources 70–71 · Notice and license 72

## Reading map

The central question is which decision a service can make after accepting a proof. The workshop, 312 members, course timetable, receipts, timestamps, labels and supplier offers are fictional. All illustrations are original. Product documentation describes particular designs. The workshop does not implement any of those products.

References were reviewed on 21 December 2026. Page numbers below refer to the German PDF. Living specifications and documentation can change.

### 1 · What the server checked, pages 3–8

- [NIST, Zero-Knowledge Proofs](https://csrc.nist.gov/Projects/pec/zkproof) introduces the statement, witness and prover–verifier setting
- [ZKProof Community Reference, version 0.3](https://docs.zkproof.org/reference.pdf), section 1.6, sets out the terminology for relations, proofs, arguments and knowledge

### 2 · Four envelopes, pages 9–15

- [Yale, CPSC 461, lecture notes 19](https://zoo.cs.yale.edu/classes/cs461/2009/attach/ln19.html), section 47, describes the three-coloring protocol with a random permutation and an edge chosen after commitment
- [Stanford, CS 355, lecture 3](https://crypto.stanford.edu/cs355/18sp/lec3.pdf), the graph-coloring example, explains hiding and binding, checking one edge and repeating the test

The four-course instance is an adaptation. The complete graph on four vertices has six edges. With three colors at least one edge has equal endpoints. A plan with exactly one such edge attains the upper bound in this example. The lab selects that edge anew before every round. The curve assumes independent uniform challenges.

### 3 · Simulating a conversation, pages 16–22

- Shafi Goldwasser, Silvio Micali and Charles Rackoff, [The Knowledge Complexity of Interactive Proof Systems](https://epubs.siam.org/doi/abs/10.1137/0218012), SIAM Journal on Computing 18(1), 1989, pp. 186–208. The paper develops interactive proofs and knowledge complexity
- The Stanford notes above explain the simulator's role. The book counts the 24 possible observations of a prescribed honest verifier in the idealized square game. That calculation alone establishes no claim about arbitrary digital verifiers

### 4 · From a receipt to constraints, pages 23–29

- [Circom, Constraint Generation](https://docs.circom.io/circom-language/constraint-generation/), especially quadratic constraints and the distinction between assignment and constraint generation
- [Circom, Background](https://docs.circom.io/background/background/), field arithmetic and rank-one constraint systems. The prime 17 and four prices are chosen for hand calculation

### 5 · From four rows to a challenge, pages 30–38

- Justin Thaler, [Proofs, Arguments, and Zero-Knowledge](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.pdf), discussions of polynomial interpolation, the Schwartz–Zippel lemma, polynomial commitments and the Fiat–Shamir transformation
- [CFRG, Fiat–Shamir Transformation, draft-irtf-cfrg-fiat-shamir-04](https://www.ietf.org/ietf-ftp/internet-drafts/draft-irtf-cfrg-fiat-shamir-04.html), transcript initialization and absorbing protocol messages. Revision 04 is an Internet-Draft, subject to change

The four-row identity concerns Booleanity alone. The illustration of random masking covers a single evaluation. A working proof system must enforce all constraints and justify its complete transcript distribution and soundness.

### 6 · Understanding offers, pages 39–45

- ZKProof Community Reference, section 1.6, for proofs versus arguments and knowledge extraction
- Jens Groth, [On the Size of Pairing-based Non-interactive Arguments](https://eprint.iacr.org/2016/260.pdf), 2016, abstract and construction, for three group elements in a proof
- Ariel Gabizon, Zachary J. Williamson and Oana Ciobotaru, [PLONK](https://eprint.iacr.org/2019/953.pdf), 2019, abstract and introduction, for the original universal updatable reference string
- Eli Ben-Sasson, Iddo Bentov, Yinon Horesh and Michael Riabzev, [Scalable, transparent, and post-quantum secure computational integrity](https://starkware.co/wp-content/uploads/2022/05/STARK-paper.pdf), 2018, introduction and execution traces, for the meaning of transparent setup
- [iden3, snarkjs](https://github.com/iden3/snarkjs), README sections on Powers of Tau, phase two and circuit setup, for differences between the documented workflows
- [RISC Zero, Receipts, zkVM 3.0](https://dev.risczero.com/api/3.0/zkvm/receipts), for the journal, verification and association with a guest program image. The supplier comparison is a suggested test plan, with no benchmark results

### 7 · Anonymous participation, pages 46–53

- [Semaphore, Circuits](https://docs.semaphore.pse.dev/technical-reference/circuits), [Frequently Asked Questions](https://docs.semaphore.pse.dev/faq) and [Proofs](https://docs.semaphore.pse.dev/guides/proofs), v4, explain the group root, scope, message and nullifier

The book borrows those concepts. A single approved list, a public choice and a first-accepted-vote rule are local policy. Labels such as K4F are fictional placeholders. The model omits real proof generation, credential management, ballot secrecy and coercion resistance.

### 8 · Applications, pages 54–61

- W3C, [Data Integrity BBS Cryptosuites](https://www.w3.org/TR/vc-di-bbs/), selective disclosure and derived proofs. Disclosing a signed age flag and comparing a hidden birth date against a chosen date require different capabilities
- [Zcash, Basics](https://zcash.readthedocs.io/en/master/rtd_pages/basics.html) for shielded transactions and visible fees. See also the [Zcash Protocol Specification](https://zips.z.cash/protocol/protocol.pdf), sections on notes, note commitments, nullifiers and balance. The book uses a simplified, fully shielded example
- Ethereum.org, [Zero-knowledge rollups](https://ethereum.org/developers/docs/scaling/zk-rollups/) and [Data availability](https://ethereum.org/developers/docs/data-availability/), for proof verification, state updates and independent reconstruction

The service-level report is a thought experiment about completeness of the input set. No provider data was used.

### 9 · Counting, pages 62–68

- PostgreSQL Global Development Group, [INSERT](https://www.postgresql.org/docs/current/sql-insert.html), sections on ON CONFLICT and RETURNING. The example assumes a unique index on the scope and full nullifier, non-null inputs, prior validation and a successful commit

## Reproducing the examples

From this directory, run `node zero-knowledge-proofs-check.cjs` with Node.js 24. The [checks](zero-knowledge-proofs-check.cjs) use built-in modules only. The lab contains an inline copy of the [teaching model](zero-knowledge-proofs-model.js). Keep the two synchronized when editing.

1. For the square, each allowed edge has six distinct ordered color observations over the six permutations. For all six pairs, each placement of the repeated color yields exactly one conflict
2. Compute the fraction of unremarkable runs as (5/6) raised to the number of rounds. It first falls below 1% at 26 and 0.1% at 38. A simulation of 1,000 runs will fluctuate
3. Enumerate the two-item selections. A total of 12 has two solutions and 8 has one. The field example checks all 17 possible evaluation points and all 17 masks at point four
4. Submit the first Saturday ballot twice. P-73 and P-91 share K4F, so only one row counts. A different day keeps the mark. A different scope changes it. The obsolete list consumes no mark
5. The script runs the printed SQL in an in-memory SQLite database, using the same unique constraint and checking the returned rows. This checks sequential examples only. PostgreSQL execution and concurrent transactions were not tested

The standalone HTML was exercised in a browser with outgoing connections blocked by its content security policy. Open the file directly. Its two panels reset independently. The simulation uses ordinary random choices and illustrative public labels. It handles no real user data and provides no cryptographic guarantees.
