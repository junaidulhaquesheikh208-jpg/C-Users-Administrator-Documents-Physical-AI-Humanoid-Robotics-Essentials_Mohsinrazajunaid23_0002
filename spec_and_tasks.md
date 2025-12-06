# Specification & Tasks (Compressed)

## Specification

### Core Requirement
Create a Docusaurus-based textbook on "Physical AI & Humanoid Robotics" with RAG chatbot integration.

### Content Structure
1.  **Introduction**: Overview of Physical AI.
2.  **Fundamentals**: Math, Physics, Programming.
3.  **Perception**: Vision, Sensors.
4.  **Kinematics & Dynamics**: Movement math.
5.  **Control**: PID, MPC.
6.  **AI/ML**: RL, Imitation Learning.
7.  **Locomotion & Manipulation**: Walking, Grasping.
8.  **HRI**: Human-Robot Interaction.
9.  **Projects**: Hands-on coding/simulations.

### Technical Spec
*   **Framework**: Docusaurus v3+
*   **Language**: TypeScript/React for UI, Python for RAG backend.
*   **Styling**: Custom CSS, Modern UI.
*   **Deployment**: GitHub Pages (User: `your-username`, Repo: `Physical-Ai-Humanoid-Robotics-Textbook_Hackhaton_Projects_0001`).
*   **RAG**: Qdrant (Vector DB), OpenAI/Gemini (LLM & Embeddings).

## Tasks

### Setup
- [x] Initialize Docusaurus project.
- [ ] Configure `docusaurus.config.ts` with correct metadata.
- [ ] Set up GitHub Actions for deployment.

### Content Creation
- [ ] Write `intro.md`.
- [ ] Write `fundamentals/*.md`.
- [ ] Write `perception/*.md`.
- [ ] Write `kinematics/*.md`.
- [ ] Write `control/*.md`.
- [ ] Write `ai-ml/*.md`.
- [ ] Write `locomotion/*.md`.
- [ ] Write `manipulation/*.md`.
- [ ] Write `hri/*.md`.
- [ ] Write `advanced/*.md`.
- [ ] Write `projects/*.md`.

### RAG Integration
- [ ] Set up Qdrant instance (Cloud or Local).
- [ ] Create Python script for content ingestion (Markdown -> Chunks -> Vectors).
- [ ] Create API/Backend for Chat (FastAPI).
- [ ] Create Frontend Chat Component (React) in Docusaurus.

### UI/UX
- [ ] Customize landing page (`src/pages/index.tsx`).
- [ ] Add custom logo and favicon.
- [ ] Style navbar and footer.

### Final Polish
- [ ] Proofread content.
- [ ] Test RAG chatbot.
- [ ] Final Deployment.
