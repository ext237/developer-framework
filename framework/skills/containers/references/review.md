# Review checks

Use these checks when a change adds or changes a `Dockerfile`, a `Containerfile`, `compose.yaml`, or `.dockerignore`.

- Each base image and each Compose image is pinned by digest, and has a dependency report.
- The image runs as a user that is not root.
- No secret is in `ENV`, `ARG`, a copied file, or a layer. Build secrets use `RUN --mount=type=secret`.
- `.dockerignore` leaves out `.git`, `.env` files, keys, and dependency folders.
- The Dockerfile uses `COPY`, not `ADD`.
- Application dependencies install from the lock file.
- The start command uses the exec form.
- Each long-running service has a health check.
- Local development ports bind to `127.0.0.1`.
- The owner approved each new service, port, and host folder mount.
- The image was built and scanned on the reviewed commit. No high or critical vulnerability is open.
