# Database Schema Proposal

## Overview
For the MVP, we use SQLite to persist Kanban board data. The schema supports multiple users and boards per user, but the MVP will only use one user and one board.

## Tables

### users
Stores user accounts. For MVP, only one user exists.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER PRIMARY KEY | Auto-incrementing user ID |
| username | TEXT UNIQUE NOT NULL | Username (e.g., 'user') |
| created_at | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

### boards
Stores Kanban boards. Each user can have multiple boards, but MVP uses one.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER PRIMARY KEY | Auto-incrementing board ID |
| user_id | INTEGER NOT NULL | Foreign key to users.id |
| name | TEXT NOT NULL | Board name (e.g., 'My Kanban') |
| data | TEXT NOT NULL | JSON string containing board state |
| created_at | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP DEFAULT CURRENT_TIMESTAMP | Last update timestamp |

## JSON Data Format
The `data` column stores the board as JSON with this structure:

```json
{
  "columns": [
    {
      "id": "col-backlog",
      "title": "Backlog",
      "cardIds": ["card-1", "card-2"]
    },
    // ... more columns
  ],
  "cards": {
    "card-1": {
      "id": "card-1",
      "title": "Task title",
      "details": "Task details"
    },
    // ... more cards
  }
}
```

## MVP Usage
- Single user with id=1, username='user'
- Single board with id=1, user_id=1, name='Kanban Studio'
- Board data matches the frontend's `BoardData` type

## Future Extensions
- Add more users
- Add board sharing/permissions
- Add card attachments, comments, etc.
- Migrate to PostgreSQL for production

## Sample Records

### users
```sql
INSERT INTO users (username) VALUES ('user');
```

### boards
```sql
INSERT INTO boards (user_id, name, data) VALUES (
  1,
  'Kanban Studio',
  '{"columns": [{"id": "col-backlog", "title": "Backlog", "cardIds": ["card-1"]}], "cards": {"card-1": {"id": "card-1", "title": "Sample task", "details": "Details here"}}}'
);
```</content>
<parameter name="filePath">c:\Users\Omprakash.Rethnam\OneDrive - Technological University Dublin\Desktop\projects\pm\docs\database-schema.md