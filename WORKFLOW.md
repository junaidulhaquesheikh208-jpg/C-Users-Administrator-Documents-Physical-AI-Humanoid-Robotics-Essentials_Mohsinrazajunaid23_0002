# Research Paper Workflow (Repeatable SDD Process)

## 🎯 Overview

This workflow enables production of high-quality, properly-cited research papers using Spec-Driven Development (SDD). It separates universal quality standards (CONSTITUTION) from project-specific execution (SPECIFICATION → PLAN → TASKS → IMPLEMENT).

---

## 🔄 Workflow Phases

### PHASE 0: Project Initialization (One-time)

```bash
sp.init
```

**Deliverables**:
- [ ] Git repository initialized
- [ ] Directory structure created (.specify/, history/, docs/)
- [ ] Template files created
- [ ] CI/CD workflows configured

**Outcome**: Ready for constitution authoring

---

### PHASE 1: Constitution (One-time, Reusable)

```bash
sp.constitution
```

**Input**: Quality standards for ALL papers in this program

**Process**:
1. Define universal principles (accuracy, clarity, reproducibility, rigor)
2. Set constitutional constraints (citation format, plagiarism, source quality)
3. Design cascading quality gates (constitution → spec → plan → tasks → paper)

**Deliverables**:
- [ ] `CONSTITUTION.md` created and finalized
- [ ] Constitutional standards documented
- [ ] Quality gates defined
- [ ] Reusable for all future papers

**Commit**:
```bash
git add CONSTITUTION.md history/prompts/constitution/
git commit -m "docs: initialize constitution (universal quality standards)"
```

**Outcome**: Foundation in place; ready to author papers

---

### PHASE 2: Per-Paper Workflow (Repeatable for each paper)

Each paper follows this sequence:

#### Step 1: Specification

```bash
sp.specify
```

**Input**: Paper topic, thesis, requirements, deadline

**Process**:
1. Create SPECIFICATION.md grounded in CONSTITUTION
2. Define thesis, length, source requirements, deadline
3. Ensure specification respects constitutional standards
4. Design paper structure aligned with thesis

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/SPECIFICATION.md` created
- [ ] Thesis clearly stated
- [ ] Source requirements specified
- [ ] Success criteria defined

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/SPECIFICATION.md history/prompts/[PAPER_ID]/
git commit -m "spec: paper [PAPER_ID] specification (thesis, sources, deadline)"
```

---

#### Step 2: Clarification

```bash
sp.clarify
```

**Input**: Specification refinements, stakeholder feedback

**Process**:
1. Refine specification based on feedback
2. Clarify ambiguities
3. Verify constitutional compliance
4. Finalize thesis and structure

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/SPECIFICATION.md` refined
- [ ] All ambiguities resolved
- [ ] Thesis locked in
- [ ] Structure finalized

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/SPECIFICATION.md history/prompts/[PAPER_ID]/
git commit -m "spec: clarify paper [PAPER_ID] specification"
```

---

#### Step 3: Planning

```bash
sp.plan
```

**Input**: Finalized specification

**Process**:
1. Create PLAN.md with phase breakdown
2. Define quality gates for each phase
3. Map evidence to each section
4. Schedule milestones
5. Identify verification checkpoints

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/PLAN.md` created
- [ ] 5 phases defined (Research → Outline → Draft → Review → Polish)
- [ ] Quality gates explicit for each phase
- [ ] Evidence mapping started
- [ ] Timeline and milestones set

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/PLAN.md history/prompts/[PAPER_ID]/
git commit -m "plan: create execution plan for paper [PAPER_ID]"
```

---

#### Step 4: Task Creation

```bash
sp.tasks
```

**Input**: Plan with phases and quality gates

**Process**:
1. Create TASKS.md with actionable tasks
2. For each task, include:
   - Evidence requirements (which sources)
   - Citation format requirements
   - Verification checkpoint
   - Quality gate (definition of "done")
3. Enable AI to execute with full context

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/TASKS.md` created
- [ ] All tasks include evidence mapping
- [ ] Citation requirements explicit
- [ ] Verification checkpoints defined
- [ ] Ready for implementation

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/TASKS.md history/prompts/[PAPER_ID]/
git commit -m "plan: break down tasks for paper [PAPER_ID] with evidence mapping"
```

---

#### Step 5: Implementation

```bash
sp.implement
```

**Input**: TASKS.md with evidence mapping and verification requirements

**Process**:
1. Execute tasks in sequence
2. For each section:
   - Write content using assigned sources
   - Include inline APA citations
   - Verify every claim against source
   - Confirm quality gate passes
3. Generate properly cited writing

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/DRAFT.md` created with all sections
- [ ] Every claim has inline citation
- [ ] All sources properly formatted (APA 7th)
- [ ] Quality gates passed for all sections
- [ ] Ready for final review

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/DRAFT.md history/prompts/[PAPER_ID]/
git commit -m "feat: write paper [PAPER_ID] draft with inline citations"
```

---

#### Step 6: Submission

After all phases complete and review passes:

**Process**:
1. Run final plagiarism check
2. Verify all citations are correct
3. Convert to PDF format
4. Embed metadata
5. Submit

**Deliverables**:
- [ ] `docs/papers/[PAPER_ID]/FINAL.pdf` created
- [ ] Zero plagiarism detected
- [ ] All claims verified
- [ ] Metadata embedded

**Commit**:
```bash
git add docs/papers/[PAPER_ID]/FINAL.pdf history/prompts/[PAPER_ID]/
git commit -m "release: paper [PAPER_ID] submitted (published)"
```

---

## 📊 Complete Workflow Map

```
sp.init
    ↓
sp.constitution ──→ Commit "initialize constitution"
    ↓
For each paper:
    sp.specify ────→ Commit "specification"
         ↓
    sp.clarify ────→ Commit "clarify specification"
         ↓
    sp.plan ───────→ Commit "create plan"
         ↓
    sp.tasks ──────→ Commit "create tasks with evidence mapping"
         ↓
    sp.implement ──→ Commit "write draft with citations"
         ↓
    [Manual Review]
         ↓
    Submit ────────→ Commit "publish paper"
         ↓
    ↺ Repeat for next paper
```

---

## 🔒 Quality Gates Embedded in Workflow

| Phase | Gate | Enforced By |
|-------|------|------------|
| Specification | Compliance with CONSTITUTION | sp.specify checks against constitutional standards |
| Clarification | Thesis clarity | sp.clarify validates thesis statement |
| Planning | Quality gates defined | sp.plan includes explicit verification points |
| Task Creation | Evidence mapping | sp.tasks requires source assignment per task |
| Implementation | Inline citations | sp.implement generates text with APA citations |
| Review | 0% plagiarism | Plagiarism detection before submission |
| Submission | Final compliance | All gates passed before publishing |

---

## 📁 Directory Structure

```
research-papers/
├── CONSTITUTION.md                    # Universal quality standards
├── .specify/
│   ├── templates/
│   │   ├── specification-template.md
│   │   ├── plan-template.md
│   │   ├── tasks-template.md
│   │   └── phr-template.md
│   ├── scripts/
│   │   ├── sp.specify
│   │   ├── sp.clarify
│   │   ├── sp.plan
│   │   ├── sp.tasks
│   │   └── sp.implement
│   └── memory/
│       └── constitution.md
├── history/
│   └── prompts/
│       ├── constitution/               # Constitutional discussions
│       │   ├── 001-phr-*.md
│       │   └── 002-phr-*.md
│       └── [PAPER_ID]/                 # Per-paper discussions
│           ├── 001-specification.md
│           ├── 002-clarification.md
│           ├── 003-plan.md
│           ├── 004-tasks.md
│           └── 005-implementation.md
├── docs/
│   └── papers/
│       └── [PAPER_ID]/
│           ├── SPECIFICATION.md        # Project requirements
│           ├── PLAN.md                 # Execution strategy
│           ├── TASKS.md                # Evidence-mapped tasks
│           ├── DRAFT.md                # Full draft with citations
│           ├── SOURCES.md              # Annotated bibliography
│           └── FINAL.pdf               # Final submission
└── .github/
    └── workflows/
        ├── test.yml                    # Test papers for quality
        ├── plagiarism-check.yml        # Plagiarism detection
        └── citation-check.yml          # Citation format verification
```

---

## 🎯 Key Design Principles

### 1. **Separation of Concerns**
- Constitution: Universal standards (one-time)
- Specification: Project requirements (per-paper)
- Plan: Execution strategy (per-paper)
- Tasks: Actionable work (per-paper)
- Implementation: Writing (per-paper)

### 2. **Quality Gates at Every Step**
- Each phase must pass constitutional standards
- Gates prevent problems from accumulating
- Verification is built into tasks, not added at end

### 3. **Evidence Mapping**
- Every task knows which sources to cite
- Every section has assigned evidence
- No fabrication or hallucination possible

### 4. **Git Workflow**
- Each major step gets its own commit
- Commit history shows progression from spec → paper
- Reversible if clarifications needed

### 5. **Reusability**
- Constitution written once, used for all papers
- Templates reused for specification, plan, tasks
- Processes become organizational standard

---

## 🚀 Quick Start (First Paper)

```bash
# Step 1: Initialize
sp.init

# Step 2: Write Constitution (one-time)
sp.constitution
git add CONSTITUTION.md
git commit -m "docs: initialize constitution"

# Step 3: Create First Paper
sp.specify
git commit -m "spec: paper-001 specification"

sp.clarify
git commit -m "spec: clarify paper-001 specification"

sp.plan
git commit -m "plan: create paper-001 plan"

sp.tasks
git commit -m "plan: create paper-001 tasks"

sp.implement
git commit -m "feat: write paper-001 draft with citations"

# Review and submit
git commit -m "release: paper-001 published"
```

---

## 📝 Notes

- **CONSTITUTION is reusable**: One constitution, unlimited papers
- **Workflows are repeatable**: Specification → Plan → Tasks → Implement pattern applies to every paper
- **Quality gates are non-negotiable**: Each gate must pass before proceeding
- **Git history is auditable**: Every decision recorded with commit
- **AI-friendly tasks**: Clear evidence mapping enables AI to generate properly cited content

---

**Workflow Version**: 1.0  
**Created**: December 2, 2025  
**Status**: ✅ Ready for first paper execution
