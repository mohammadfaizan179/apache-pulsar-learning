# Module 2: Apache Pulsar Basics — Examples

## 1. Start and inspect the local environment

```sh
docker compose up -d
docker compose ps
docker compose exec pulsar bin/pulsar-admin brokers healthcheck
docker compose exec pulsar bin/pulsar-admin clusters list
```

Open Dekaf at <http://localhost:8090>.

## 2. Run the client health demo

```sh
docker compose run --rm app python module_02_apache_pulsar_basics/examples/health_demo.py
```

The script verifies broker connectivity, creates a topic through a producer, and subscribes to it.

## 3. Inspect CLI-created resources

```sh
docker compose exec pulsar bin/pulsar-admin tenants list
docker compose exec pulsar bin/pulsar-admin namespaces list public
docker compose exec pulsar bin/pulsar-admin topics list public/default
```

Clean up the demo subscription when finished:

```sh
docker compose exec pulsar bin/pulsar-admin topics delete-subscription \
  persistent://public/default/module-02-basics -s module-02-health-demo
```
