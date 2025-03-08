import express from "express";
import cors from "cors";
import sqlite3 from "sqlite3";
import { open } from "sqlite";

const app = express();
const PORT = 5000;

// Middleware
app.use(cors());
app.use(express.json());

// Database Setup
const dbPromise = open({
  filename: "./tasks.db",
  driver: sqlite3.Database,
});

async function setupDatabase() {
  const db = await dbPromise;
  await db.exec(`
    CREATE TABLE IF NOT EXISTS tasks (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      content TEXT NOT NULL,
      completed BOOLEAN DEFAULT 0
    )
  `);
}
setupDatabase();

// Get all tasks
app.get("/api/tasks", async (req, res) => {
  try {
    const db = await dbPromise;
    const tasks = await db.all("SELECT * FROM tasks");
    res.json(tasks);
  } catch (error) {
    res.status(500).json({ error: "Failed to fetch tasks" });
  }
});

// Add a task
app.post("/api/tasks", async (req, res) => {
  try {
    const { content } = req.body;
    if (!content.trim()) {
      return res.status(400).json({ error: "Task content cannot be empty" });
    }
    const db = await dbPromise;
    const result = await db.run("INSERT INTO tasks (content, completed) VALUES (?, ?)", [
      content,
      false,
    ]);
    res.json({ id: result.lastID, content, completed: false });
  } catch (error) {
    res.status(500).json({ error: "Failed to add task" });
  }
});

// Toggle task completion
app.patch("/api/tasks/:id", async (req, res) => {
  try {
    const { id } = req.params;
    const { completed } = req.body;
    const db = await dbPromise;
    await db.run("UPDATE tasks SET completed = ? WHERE id = ?", [completed, id]);
    res.sendStatus(204);
  } catch (error) {
    res.status(500).json({ error: "Failed to update task" });
  }
});

// Delete a task
app.delete("/api/tasks/:id", async (req, res) => {
  try {
    const { id } = req.params;
    const db = await dbPromise;
    await db.run("DELETE FROM tasks WHERE id = ?", [id]);
    res.sendStatus(204);
  } catch (error) {
    res.status(500).json({ error: "Failed to delete task" });
  }
});

// Start server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});


