# Nexus AI Resume Assessor Architecture

## Approach
The goal of this prototype was to demonstrate an end-to-end flow for taking unparsed resumes, matching them against multiple roles, and providing multi-dimensional scorecards with qualitative reasoning. 

To overcome local execution environment barriers (the lack of an available Python interpreter in the host environment), the architecture was shifted to run **entirely client-side** using Vanilla HTML, CSS, and Javascript. 
- **Design System:** Utilizes deep "dark mode" aesthetics, custom gradients, global CSS variables, and glassmorphism.
- **Data Layer:** 10 diverse candidates spanning Frontend, Backend, PM, and Data Science, paired with 3 distinct target job descriptions.
- **AI Processing Simulation:** A local, deterministic scoring engine replicates traditional LLM generation by matching core domain keywords, analyzing textual seniority markers (e.g., "senior", "manager", "startup"), and synthesizing "AI reasoning" strings that justify the generated scores. This simulation mirrors exactly how an integrated API pipeline (such as prompting OpenAI GPT-4 with structured outputs) would evaluate a candidate matrix in production.

## Assumptions
1. **Document Ingestion is solved:** We bypassed raw OCR and text-extraction from PDFs, operating on the assumption that raw text strings are already successfully parsed from candidate uploaded documents.
2. **Deterministic Evaluation is OK for the Demo:** A pure API-driven matching algorithm takes significant processing time (approx. 5-10 seconds per resume per role = 150 seconds for 10x3 matrix). For immediate evaluation in an interactive demo, rapid simulated responses provide higher ROI for demonstrating the *platform capabilities*.
3. **No Database Needed:** All state resides in-memory (in `state.assessmentResults`) to keep the prototype lightweight and require zero installation out-of-the-box.

## Limitations
- **No Persistence:** Refreshing the browser resets the candidate evaluations.
- **Mock AI:** The evaluation heavily depends on boolean keyword intersections rather than pure semantic understanding. It parses 'startup' to deduce high adaptivity. A true LLM would abstractly recognize 'worked inside a 5-person company' as equivalent to 'startup'. (However, the production backend code to use an LLM API does exist in `backend/ai_engine.py`! It just requires Python to run).

## Usage
Simply double-click `frontend/index.html` in your web browser. No compilation or server required.
