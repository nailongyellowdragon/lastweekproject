# myflaskapp

Hotel booking page made with Flask and PostgreSQL, for the Web App Design
deployment lab. The page lists the bookings in the `"BookOrder"` table and has
a form to add a new one.

**Live URL:** (add the onrender.com URL here)

## Deployment

**Platform:** Render (web service) + Render Postgres, both Free, region Singapore

| Setting | Value |
|---|---|
| Language | Python 3 |
| Branch | main |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |

Every `git push` to `main` deploys the new version.

### Environment variables

- `DATABASE_URL`: the PostgreSQL connection string (on Render, the Internal Database URL)
- `SECRET_KEY`: a random string, used by Flask for the messages on the page

The values are only in `.env` on my computer and in Render's Environment.

### Load the database

`hotel.sql` is not in this repository because it has names, phone numbers and emails in it.

1. Export the local `hotel` database without owners and privileges:

   ```
   pg_dump -U postgres -O -x -d hotel -f hotel.sql
   ```

2. Restore it on Render with the External Database URL:

   ```
   psql -d "<External Database URL>" -f hotel.sql
   ```

3. Check it: `SELECT * FROM "BookOrder";`

## Run it locally

```
copy .env.example .env
pip install -r requirements.txt
flask --app app run
```

Fill in `.env` before starting the app, then open http://localhost:5000.

## Run it with Docker

```
docker build -t myflaskapp .
docker run -p 8000:8000 --env-file .env myflaskapp
```

In the container, `localhost` is the container itself, so use the External
Database URL or `host.docker.internal` in `.env`.
