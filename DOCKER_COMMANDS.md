# Docker Command Reference

Quick reference for image, container, build, and Docker Compose commands used while working with this repository.

## Images

| Command | Purpose |
| --- | --- |
| `docker image ls` | List images |
| `docker image ls -a` | List all images |
| `docker image pull IMAGE` | Download an image |
| `docker image build -t NAME .` | Build an image |
| `docker image rm IMAGE` | Remove an image |
| `docker image rm -f IMAGE` | Force-remove an image |
| `docker image tag IMAGE TAG` | Create an image tag |
| `docker image push IMAGE` | Push an image |
| `docker image inspect IMAGE` | Show detailed image information |
| `docker image history IMAGE` | Show image layers |

## Containers

| Command | Purpose |
| --- | --- |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker create IMAGE` | Create a container without starting it |
| `docker run IMAGE` | Create and start a new container |
| `docker run -d IMAGE` | Run a container in the background |
| `docker run --name NAME IMAGE` | Set a container name |
| `docker run -p 8080:80 IMAGE` | Publish a container port on the host |
| `docker run -e KEY=VALUE IMAGE` | Set an environment variable |
| `docker run --env-file .env IMAGE` | Load environment variables from a file |
| `docker run -v ... IMAGE` | Mount a volume or bind mount |
| `docker run --rm IMAGE` | Remove the container after it exits |
| `docker run -it IMAGE bash` | Start an interactive Bash terminal |
| `docker start CONTAINER` | Start an existing container |
| `docker stop CONTAINER` | Gracefully stop a container |
| `docker restart CONTAINER` | Restart a container |
| `docker kill CONTAINER` | Forcefully stop a container |
| `docker rm CONTAINER` | Remove a stopped container |
| `docker rm -f CONTAINER` | Force-remove a container |
| `docker logs CONTAINER` | View container logs |
| `docker logs -f CONTAINER` | Follow container logs continuously |
| `docker exec -it CONTAINER bash` | Open an interactive shell in a running container |
| `docker exec CONTAINER COMMAND` | Execute a command in a running container |
| `docker inspect CONTAINER` | Show detailed container information |
| `docker stats` | Show live resource usage |
| `docker cp` | Copy files between a container and the local filesystem |
| `docker pause CONTAINER` | Pause a container's processes |
| `docker unpause CONTAINER` | Resume a paused container |

## Docker Build

| Command | Purpose |
| --- | --- |
| `docker build .` | Build an image from a Dockerfile |
| `docker build -t my-app .` | Build and name/tag an image |
| `docker build -t my-app:1.0 .` | Build an image with a specific tag |
| `docker build -f Dockerfile.prod .` | Build using a specific Dockerfile |
| `docker build --no-cache -t my-app .` | Build without using cache |
| `docker build --pull -t my-app .` | Pull newer base images before building |
| `docker build --build-arg KEY=value .` | Pass a build-time argument |
| `docker build --platform linux/amd64 .` | Build for a specific platform |
| `docker build --target builder .` | Build a specific stage in a multi-stage Dockerfile |
| `docker build --progress=plain .` | Show detailed build output |
| `docker build --quiet .` | Show only the resulting image ID |
| `docker build -t my-app:latest .` | Build and tag an image as `latest` |
| `docker build -t username/my-app:1.0 .` | Build with a registry/repository name |
| `docker build --no-cache --pull -t my-app .` | Build without cache after pulling an updated base image |

## Docker Compose

| Command | Purpose |
| --- | --- |
| `docker compose up` | Create and start services |
| `docker compose up -d` | Start services in the background (detached mode) |
| `docker compose up --build` | Rebuild images and start services |
| `docker compose down` | Stop and remove containers and networks |
| `docker compose down -v` | Stop and remove containers, networks, and volumes |
| `docker compose stop` | Stop containers without removing them |
| `docker compose start` | Start previously stopped containers |
| `docker compose restart` | Restart services |
| `docker compose ps` | Show Compose containers |
| `docker compose logs` | View service logs |
| `docker compose logs -f` | Follow service logs continuously |
| `docker compose build` | Build service images |
| `docker compose pull` | Pull service images |
| `docker compose exec SERVICE COMMAND` | Execute a command inside a running service container |
| `docker compose run SERVICE COMMAND` | Create a temporary container and run a command |
| `docker compose config` | Validate or display the Compose configuration |
| `docker compose top` | Show processes running inside services |

## Repository examples

Start the Pulsar broker and Dekaf UI in the background:

```sh
docker compose up -d
```

Open Dekaf at `http://localhost:8090`. Check service status and follow the UI
and broker logs:

```sh
docker compose ps
docker compose logs -f dekaf pulsar
```

Run the Python example in a temporary app container:

```sh
docker compose run --rm app python examples/hello_pulsar.py
```

Stop the services and remove their containers and network:

```sh
docker compose down
```
