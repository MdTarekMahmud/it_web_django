# Deploy on Render Free

## 1. Put the project on GitHub

Create a new GitHub repository and push this project.

## 2. Create a Render account

Sign in at `render.com` and connect your GitHub account.

## 3. Deploy the project

Render can detect the included `render.yaml`, or you can create a new Web Service manually.

If you create it manually, use:

- Runtime: `Python`
- Build Command: `./build.sh`
- Start Command: `gunicorn config.wsgi:application`

## 4. Set environment variables

Use these variables in Render:

- `DJANGO_SECRET_KEY`: generate a long random value
- `DEBUG`: `False`
- `ALLOWED_HOSTS`: your Render domain, for example `nexagrid-it.onrender.com`
- `CSRF_TRUSTED_ORIGINS`: your full Render URL, for example `https://nexagrid-it.onrender.com`

## 5. Open the site

After deployment finishes, open the Render URL.

## Notes

- This project currently uses `SQLite`, which is acceptable for a simple brochure website.
- On free hosting, SQLite is not ideal for important persistent data.
- If you later add contact form storage, user accounts, or a dashboard, move to a managed database.
