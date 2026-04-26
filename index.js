const express = require("express");

const app = express();
const port = process.env.PORT || 3000;
const appName = process.env.APP_NAME || "Tugas PaaS Saya";

app.get("/", (req, res) => {
  res.status(200).send(`
    <!doctype html>
    <html lang="id">
      <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>${appName}</title>
        <style>
          body {
            font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 32px;
            background: linear-gradient(135deg, #e0f2fe, #f0fdf4);
            color: #0f172a;
          }
          .card {
            max-width: 760px;
            margin: 0 auto;
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.08);
          }
          h1 {
            margin-top: 0;
            color: #0f766e;
          }
          .meta {
            color: #334155;
            line-height: 1.6;
          }
          code {
            background: #f1f5f9;
            padding: 2px 6px;
            border-radius: 6px;
          }
        </style>
      </head>
      <body>
        <main class="card">
          <h1>${appName}</h1>
          <p class="meta">Deployment berhasil. Aplikasi web dapat diakses publik.</p>
          <p class="meta">Endpoint cek status: <code>/health</code></p>
          <p class="meta">Waktu server: ${new Date().toISOString()}</p>
        </main>
      </body>
    </html>
  `);
});

app.get("/health", (req, res) => {
  res.status(200).json({
    status: "ok",
    appName,
    uptimeSeconds: Number(process.uptime().toFixed(2)),
    timestamp: new Date().toISOString(),
  });
});

app.listen(port, () => {
  console.log(`Server running on port ${port}`);
  console.log(`APP_NAME=${appName}`);
});
