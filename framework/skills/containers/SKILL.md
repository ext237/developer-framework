---
name: containers
description: Rules to write and change container files - Dockerfile, Containerfile, compose.yaml, and .dockerignore - for Docker or Podman. Covers pinned base images, a non-root user, no secrets in image layers, small images, health checks, and image scans. Use when a task adds or changes a container file, builds or runs a container image, or reviews one. Not for HTML or CSS layout containers.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Containers

**Goal:** each container image is small, current, and safe. It builds the same way each time, and it runs with the smallest permissions.

A container is a packaged copy of an application and its system files, built from a `Dockerfile` or a `Containerfile`. This skill is not about HTML or CSS layout containers.

## Always apply

1. Use an official base image, or an image from a verified publisher. Write the dependency report with the `dependencies` skill before you add or change a base image.
2. Pin each base image by digest, and keep the tag: `FROM python:<tag>@sha256:<digest>`.
3. Use the smallest base image that works, such as a `slim` image. Use a multi-stage build when the build needs tools that the application does not need.
4. Run the application as a user that is not root. Add a `USER` line after the install steps.
5. Never put a secret in the image. No secret in `ENV`, `ARG`, a copied file, or a layer. For a secret at build time, use `RUN --mount=type=secret`. Give secrets to the container at run time.
6. Keep a `.dockerignore` file. Leave out `.git`, `.env` files, keys, local data, logs, and dependency folders such as `node_modules`.
7. Use `COPY`, not `ADD`. Copy only the files that the image needs.
8. Install system packages with exact versions when the package manager can. Remove the package lists in the same `RUN` line.
9. Install application dependencies from the lock file, with the commands in the `dependencies` skill.
10. Use the exec form for the start command: `CMD ["python", "-m", "app"]`. The application then gets the stop signals.
11. Add a `HEALTHCHECK`, or a health check in `compose.yaml`, for each long-running service.
12. Run one main process in each container.
13. Ask the owner before you add a new service, open a new port, or mount a host folder.

## Compose files

1. Pin each image by digest, as for a base image.
2. Keep secrets out of `compose.yaml`. Use an `.env` file that Git ignores, or Compose secrets.
3. For local development, bind ports to `127.0.0.1`, such as `"127.0.0.1:8080:8080"`. A port with no address is open to the network.
4. Use `depends_on` with `condition: service_healthy` when a service needs another service to be ready.
5. Use named volumes for data that must stay. Do not keep data only in the container.
6. Set memory and CPU limits for each service that can use a large amount.

## Run on changed files before you hand back

| Changed file | Command |
| --- | --- |
| `Dockerfile` or `Containerfile` | `hadolint <file>`, when hadolint is installed |
| `compose.yaml` | `docker compose config --quiet` |
| Any container file | Build the image. Run the container, and check that the health check passes. |

When Docker Scout is available, scan the built image: `docker scout cves <image>`. Report each high or critical vulnerability.
Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Review a container file | [references/review.md](references/review.md) |
