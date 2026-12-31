import { randomUUID } from 'node:crypto'
import { closeSync, lstatSync, mkdirSync, openSync, realpathSync } from 'node:fs'
import { basename, dirname, resolve } from 'node:path'
import { DatabaseSync } from 'node:sqlite'

export type Entry = {
  namespace: string
  topic: string
  key: string
  value: string
  revision: string
}

function privatePath(path: string): string {
  if (!process.getuid) throw new Error('Store requires POSIX ownership checks')
  const uid = process.getuid()
  const target = resolve(path)
  const dir = dirname(target)
  mkdirSync(dir, { recursive: true, mode: 0o700 })
  const parent = lstatSync(dir)
  if (!parent.isDirectory() || parent.uid !== uid || (parent.mode & 0o777) !== 0o700) {
    throw new Error('Store needs a private directory owned by you (0700)')
  }

  // Resolve system aliases such as /var before opening SQLite and its sidecars.
  const db = resolve(realpathSync(dir), basename(target))
  for (const suffix of ['-journal', '-shm', '-wal', '']) {
    const file = db + suffix
    const stat = lstatSync(file, { throwIfNoEntry: false })
    if (stat && (!stat.isFile() || stat.nlink !== 1 || stat.uid !== uid ||
        (stat.mode & 0o777) !== 0o600)) {
      throw new Error('Store files must be regular files without links owned by you (0600)')
    }
    if (!suffix && !stat) closeSync(openSync(db, 'wx', 0o600))
  }
  return db
}

export class Store {
  #db: DatabaseSync

  constructor(path: string) {
    this.#db = new DatabaseSync(privatePath(path))
    try {
      this.#db.exec(`
        PRAGMA trusted_schema = OFF;
        PRAGMA busy_timeout = 3000;
        PRAGMA secure_delete = ON;
        CREATE TABLE IF NOT EXISTS entries (
          namespace TEXT NOT NULL,
          topic TEXT NOT NULL,
          key TEXT NOT NULL,
          value TEXT NOT NULL,
          revision TEXT NOT NULL,
          PRIMARY KEY(namespace, topic, key)
        ) STRICT, WITHOUT ROWID;
      `)
    } catch (error) {
      this.close()
      throw error
    }
  }

  list(namespace: string, topic: string): Entry[] {
    return this.#db.prepare(`
      SELECT namespace, topic, key, value, revision FROM entries
      WHERE namespace = ? AND topic = ? ORDER BY key
    `).all(namespace, topic).map(row => ({ ...row } as Entry))
  }

  // Each conditional write is one atomic SQLite transaction, with no read/write gap.
  put(namespace: string, topic: string, key: string, value: string, expected: string | null): Entry {
    const revision = randomUUID()
    const result = expected === null
      ? this.#db.prepare(`
          INSERT INTO entries(namespace, topic, key, value, revision) VALUES (?, ?, ?, ?, ?)
          ON CONFLICT(namespace, topic, key) DO NOTHING
        `).run(namespace, topic, key, value, revision)
      : this.#db.prepare(`
          UPDATE entries SET value = ?, revision = ?
          WHERE namespace = ? AND topic = ? AND key = ? AND revision = ?
        `).run(value, revision, namespace, topic, key, expected)
    if (result.changes !== 1) throw new Error('revision conflict')
    return { namespace, topic, key, value, revision }
  }

  delete(namespace: string, topic: string, key: string, expected: string): void {
    const result = this.#db.prepare(`
      DELETE FROM entries WHERE namespace = ? AND topic = ? AND key = ? AND revision = ?
    `).run(namespace, topic, key, expected)
    if (result.changes !== 1) throw new Error('revision conflict')
  }

  close(): void {
    this.#db.close()
  }
}
