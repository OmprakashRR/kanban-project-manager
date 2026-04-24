# Frontend AGENTS Guide

## Purpose
This document describes the existing frontend code structure and how the current Kanban demo is implemented. It is intended for agents working on the project.

## Project structure

- `frontend/package.json` - Next.js app dependency and task definitions.
- `frontend/src/app/page.tsx` - App entry point. Renders the `KanbanBoard` component.
- `frontend/src/app/layout.tsx` - Root layout with global fonts and metadata.
- `frontend/src/components/` - Main UI components for the Kanban board.
- `frontend/src/lib/kanban.ts` - Board data model, initial seed data, and drag/drop utility logic.
- `frontend/tests/kanban.spec.ts` - Playwright end-to-end tests for the running app.
- `frontend/src/components/KanbanBoard.test.tsx` and `frontend/src/lib/kanban.test.ts` - unit tests.

## Main frontend flow

### `KanbanBoard` (`src/components/KanbanBoard.tsx`)
- Client component using `useState` to manage local board state.
- Uses `@dnd-kit/core` for drag and drop.
- Handles:
  - column rename
  - add card
  - delete card
  - card reordering and moving between columns
- Renders:
  - `KanbanColumn` for each board column
  - `DragOverlay` for the drag preview

### `KanbanColumn` (`src/components/KanbanColumn.tsx`)
- Droppable container using `useDroppable`.
- Uses `SortableContext` and vertical sorting strategy.
- Renders:
  - column title input
  - `KanbanCard` list
  - `NewCardForm`

### `KanbanCard` (`src/components/KanbanCard.tsx`)
- Sortable item using `useSortable`.
- Displays card title, details and delete button.
- Has drag styling and opacity while dragging.

### `NewCardForm` (`src/components/NewCardForm.tsx`)
- Toggles between a single button and a card entry form.
- Collects title and details.
- Calls `onAdd` when the form is submitted.

### `KanbanCardPreview` (`src/components/KanbanCardPreview.tsx`)
- Drag overlay preview for the active card.

### `lib/kanban.ts`
- Defines `Card`, `Column`, and `BoardData` types.
- Provides `initialData` seed board.
- Implements `moveCard(columns, activeId, overId)` for reordering and cross-column drops.
- Provides a simple `createId(prefix)` helper.

## Existing tests

### Unit tests
- `src/components/KanbanBoard.test.tsx`
  - renders five columns
  - renames a column
  - adds and removes a card
- `src/lib/kanban.test.ts`
  - reorders cards in the same column
  - moves cards between columns
  - drops cards at the end of a column

### End-to-end tests
- `tests/kanban.spec.ts`
  - verifies board loads
  - adds a card via UI
  - moves a card using drag interactions

## Notes for agents

- The frontend is currently a local demo with all state kept in memory.
- No backend API integration exists yet.
- Do not change the data model without confirming the backend design.
- Preserve the clean and simple UI style while implementing backend and AI integration.
