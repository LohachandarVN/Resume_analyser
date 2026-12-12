
"""Local keyword-based resume analyzer. Standard library only."""

import json
import re
import sqlite3
from pathlib import Path
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent
DB = ROOT / 'history.db'

SKILLS = [
    'java', 'python', 'c', 'c++', 'c#', 'sql',
    'html', 'css', 'javascript', 'react', 'angular',
    'git', 'linux', 'oop', 'data structures',
    'spring boot', 'flask', 'fastapi', 'sqlite',
    'mysql', 'rest api', 'testing', 'docker',
    'aws', 'excel', 'communication'
]


# Resume analysis
def analyze(resume, job):

    def extract(text):
        return {
            s for s in SKILLS
            if re.search(
                r'(?<![\w+#])' + re.escape(s) + r'(?![\w+#])',
                text.lower()
            )
        }

    required = extract(job)
    matched = required & extract(resume)

    return {
        'matched': sorted(matched),
        'missing': sorted(required - matched),
        'score': round(
            100 * len(matched) / len(required), 1
        ) if required else None
    }


# Database connection
def connect(path=DB):

    conn = sqlite3.connect(path)

    try:
        conn.row_factory = sqlite3.Row
        conn.execute((ROOT / 'schema.sql').read_text())
        return conn

    except Exception:
        conn.close()
        raise


# Save analysis result
def save(result, path=DB):

    with closing(connect(path)) as conn:

        with conn:
            conn.execute(
                '''
                INSERT INTO history(score, matched, missing)
                VALUES (?, ?, ?)
                ''',
                (
                    result['score'],
                    ', '.join(result['matched']),
                    ', '.join(result['missing'])
                )
            )


# Retrieve analysis history
def history(path=DB):

    with closing(connect(path)) as conn:

        return [
            dict(row)
            for row in conn.execute(
                'SELECT * FROM history ORDER BY id DESC LIMIT 20'
            )
        ]


# HTTP request handler
class Handler(BaseHTTPRequestHandler):

    def reply(self, data, status=200):

        payload = json.dumps(data).encode()

        self.send_response(status)
        self.send_header(
            'Content-Type', 'application/json'
        )
        self.end_headers()
        self.wfile.write(payload)


    # Handle GET requests
    def do_GET(self):

        if self.path == '/api/history':
            return self.reply(history())

        # Ignore browser favicon requests
        if self.path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return

        files = {
            '/': ('index.html', 'text/html'),
            '/style.css': ('style.css', 'text/css'),
            '/script.js': ('script.js', 'application/javascript')
        }

        if self.path not in files:
            return self.send_error(404)

        name, mime = files[self.path]

        self.send_response(200)
        self.send_header(
            'Content-Type', mime + '; charset=utf-8'
        )
        self.end_headers()

        self.wfile.write(
            (ROOT / 'static' / name).read_bytes()
        )


    # Handle POST requests
    def do_POST(self):

        if self.path != '/api/analyze':
            return self.send_error(404)

        try:

            size = int(
                self.headers.get('Content-Length', '0')
            )

            if not 0 < size <= 200000:
                raise ValueError()

            data = json.loads(self.rfile.read(size))

            resume = data['resume']
            job = data['job']

            if (
                not isinstance(resume, str)
                or not isinstance(job, str)
                or not resume.strip()
                or not job.strip()
            ):
                raise ValueError()

        except (ValueError, KeyError, TypeError):

            return self.reply(
                {
                    'error':
                    'Enter valid resume and job description text.'
                },
                400
            )

        result = analyze(resume, job)

        if result['score'] is not None:
            save(result)

        self.reply(result)


# Start application
if __name__ == '__main__':

    print('Open http://127.0.0.1:8000 (Ctrl+C to stop)')

    with ThreadingHTTPServer(
        ('127.0.0.1', 8000), Handler
    ) as server:

        try:
            server.serve_forever()

        except KeyboardInterrupt:
            print('\nServer stopped successfully.')
