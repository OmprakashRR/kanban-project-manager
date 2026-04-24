# Project plan

## Goal
Build a local Project Management MVP with a Next.js frontend, FastAPI backend, SQLite persistence, Docker packaging, and an AI-enabled Kanban assistant.

## Success criteria
- A user can sign in with dummy credentials.
- The app shows a single Kanban board with rename, drag/drop, add, and delete card actions.
- The Kanban data persists via a backend API and SQLite.
- An AI chat sidebar can inspect the board and optionally update it.
- Everything runs locally in Docker with simple start/stop scripts.

---

## Part 1: Plan

### Goals
- Document the project approach and implementation plan.
- Create `frontend/AGENTS.md` describing current frontend code.
- Confirm scope and architecture before implementation.

### Substeps
- [x] Review existing frontend code and tests.
- [x] Create `frontend/AGENTS.md` with component and test summary.
- [x] Expand this plan into detailed steps, test cases, and success criteria.
- [x] Get user approval before proceeding.

### Test criteria
- `frontend/AGENTS.md` exists and accurately summarizes the frontend.
- `docs/PLAN.md` contains a detailed step-by-step implementation plan.

---

## Part 2: Scaffolding

### Goals
- Establish root Docker and backend scaffolding.
- Make sure the backend can serve a static page and a simple API.

### Substeps
- [x] Create backend folder with FastAPI app and simple API route (`/api/ping`).
- [x] Add `Dockerfile` at repo root using Python and uv.
- [x] Add start/stop scripts in `scripts/` for Windows, Mac, Linux.
- [ ] Configure backend to serve static files from the frontend build output.
- [x] Add a minimal root HTML or static page test.

### Test criteria
- Docker builds successfully.
- Container starts and responds on `GET /` and `GET /api/ping`.
- `backend` app runs with no missing package errors.

---

## Part 3: Add in Frontend

### Goals
- Build the existing frontend and serve it through the backend.
- Preserve the current demo Kanban experience.

### Substeps
- [x] Confirm `next build` completes successfully.
- [x] Add static build step to backend Docker workflow.
- [x] Serve built frontend assets at `/` from FastAPI.
- [x] Verify the local UI renders the Kanban board from the current demo.
- [x] Add integration validation to the scaffolded backend.

### Test criteria
- [x] `npm run build` passes in `frontend`.
- [x] Visiting `/` in the running app serves the built frontend.
- [x] The Kanban board loads and renders five columns.

---

## Part 4: Add fake user sign in experience

### Goals
- Add a simple login flow with hardcoded credentials.
- Ensure the board is protected until sign in.

### Substeps
- [x] Implement login state on the frontend.
- [x] Create login page / component and route guard.
- [x] Use credentials `user` / `password` only.
- [x] Add logout support.
- [x] Keep the Kanban demo stateful behind login.

### Test criteria
- [x] Visiting `/` redirects to login when unauthenticated.
- [x] Correct credentials show the Kanban board.
- [x] Logout returns to the login screen.
- [x] Invalid credentials remain on login.

---

## Part 5: Database modeling

### Goals
- Define a persistent data model for user boards.
- Store board state in SQLite, using JSON for flexible board data.

### Substeps
- [x] Propose a SQLite schema in docs.
- [x] Define tables for users, boards, and board JSON.
- [x] Save schema and sample record format in `docs/`.
- [ ] Get user approval for the schema before coding.

### Test criteria
- [x] Schema is documented in `docs/`.
- [x] The schema supports multiple users, one board per user, and board JSON.

---

## Part 6: Backend

### Goals
- Add API routes for reading and updating the Kanban board.
- Persist state in SQLite and create the database if missing.

### Substeps
- [x] Add `GET /api/board` to fetch board data.
- [x] Add `PATCH /api/board` or similar to update board state.
- [x] Add `POST /api/auth/login` and `POST /api/auth/logout` if needed.
- [x] Implement SQLite initialization on startup.
- [x] Add backend unit tests for routes and persistence.

### Test criteria
- [x] Backend routes return valid board JSON.
- [x] Updates persist across requests.
- [x] SQLite file is created automatically.
- [x] Unit tests cover board retrieval and update.

---

## Part 7: Frontend + Backend

### Goals
- Wire the frontend to the backend API instead of in-memory state.
- Make the app persist board changes.

### Substeps
- [x] Load board data from `GET /api/board` on login or page load.
- [x] Send changes to backend when renaming columns, adding, deleting, or moving cards.
- [x] Keep the UI responsive and handle simple loading states.
- [x] Preserve the current Kanban UI style.

### Test criteria
- [x] Board state reloads from backend on refresh.
- [x] UI actions result in backend updates.
- [x] Integration tests verify persistence across reloads.

---

## Part 8: AI connectivity

### Goals
- Connect the backend to OpenRouter for AI requests.
- Validate the AI path with a simple test.

### Substeps
- [x] Add backend AI service using `OPENROUTER_API_KEY`.
- [x] Implement route `POST /api/ai/check` or similar.
- [x] Call `openai/gpt-4o-mini` for a simple prompt.
- [x] Add a backend test verifying that a sample prompt returns expected output (e.g. "2+2").

### Test criteria
- [x] AI backend route returns a valid model response.
- [x] The OpenRouter key is used securely from `.env`.
- [x] Simple connectivity test passes.

---

## Part 9: Structured AI outputs

### Goals
- Send board state and user question to the AI.
- Parse structured responses that may include board updates.

### Substeps
- [x] Define a stable structured output schema.
- [x] Send board JSON, user prompt, and conversation history to the model.
- [x] Parse model output and separate text response from board actions.
- [x] Apply optional board updates on the backend.
- [x] Add thorough unit tests for the parser and update flow.

### Test criteria
- [x] AI responses can include both text and board updates.
- [x] Backend correctly applies valid board updates.
- [x] Tests cover parsing and update application.

---

## Part 10: AI chat sidebar UI

### Goals
- Add an AI chat sidebar to the frontend.
- Allow the AI to answer questions and optionally update the board.

### Substeps
- [x] Implement sidebar UI and chat message state.
- [x] Send messages to backend AI route.
- [x] Display AI responses in the sidebar.
- [x] Refresh board state automatically when the AI updates it.
- [x] Add UI tests for chat send/receive and board refresh.

### Test criteria
- [x] Sidebar chat is visible and usable.
- [x] AI responses appear after sending messages.
- [x] Board refreshes when the backend returns an updated board.
- [x] End-to-end tests cover the complete chat flow.
