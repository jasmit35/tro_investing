# TRO Investing - System Guide

## Development

Follow the instructions in the Workflow User's Guide.


## Deployment to Test

### Make sure all changes have been commited to git, both local and github.

```
cd /Users/jeff/devl/other_computer_projects/tro_investing
git status

On branch feature/v26.1.0.0
Your branch is up to date with 'github/feature/v26.1.0.0'.

nothing to commit, working tree clean
```

### Prep the cluster

Insure the cluster is available

```
cd /Users/jeff/devl/computer_server_projects/test_swarm
vagrant up
vagrant ssh test-swarm-manager-2
docker node ls
```

Check that a version of the container is not already running.

```
./bin/doc_rm_all.sh
./bin/doc_ls_all.sh
exit
```

### Prep the database

Make sure the database is available.

```
psql -h meraki -d test -U tro
\q
```
[Re]Create the new tables.

```
cd /Users/jeff/devl/other_computer_projects/tro/src/models/ddl
psql -h meraki -U tro -d test
\i accounts.sql
\i securities.sql
\i categories.sql
\i transactions.sql
\i invest_trans.sql

\dt tro.*
            List of relations
 Schema |      Name       | Type  | Owner
--------+-----------------+-------+-------
 tro    | accounts        | table | tro
 tro    | categories      | table | tro
 tro    | category_groups | table | tro
 tro    | category_types  | table | tro
 tro    | securities      | table | tro
 tro    | invest_trans    | table | tro
 tro    | transactions    | table | tro
(7 rows)
```

### Prep NFSStorage

Remove any old files before we start testing

```
export ENVIRONMENT=test
cd /Users/jeff/devl/other_computer_projects/tro_investing
make clean
```

### Double check version number settings

```bash
cd /Users/jeff/devl/other_computer_projects/tro_investing
vi Makefile_env
vi src/tro_investing/python/services/version.py
vi pyproject.toml
vi ansible/playbooks/start_test_service.yaml
vi ansible/playbooks/start_prod_service.yaml
```
### Check the image

Make sure the desired version of the image is available on Docker Hub.

* Start Docker Desktop.
* If the desired version is available, skip to the next step

```
make build-image
```

Use DD to push the image to Docker Hub.


### Prep ansible

* Review the ansible script used for deploying the service.
* Make sure the hosts, image and mount settings are correct.

```
cd /Users/jeff/devl/other_computer_projects/tro_investing/ansible
vi playbooks/start_test_service.yaml
```
### Start the service

```
cd /Users/jeff/devl/other_computer_projects/tro_investing
make start-service

```
### Check the results

```
cd /Users/jeff/devl/computer_server_projects/test_swarm
vagrant ssh test-swarm-manager-2
./bin/doc_ls_all.sh
```






## Deployment to Prod

### Merge the branch into master and tag it.



### Make sure all changes have been commited to git, both local and synology.

```
cd /Users/jeff/devl/other_computer_projects/tro_investing
git status

On branch feature/v26.1.0.0
Your branch is up to date with 'github/feature/v26.1.0.0'.

nothing to commit, working tree clean
```

### Prep the cluster

Insure the cluster is available

```
cd /Users/jeff/devl/computer_server_projects/test_swarm
vagrant up
vagrant ssh test-swarm-manager-2
docker node ls
```

Check that a version of the container is not already running.

```
./bin/doc_rm_all.sh
./bin/doc_ls_all.sh
exit
```


Make sure all changes have been commited to git, both local and github.


Insure the database is available.

```
psql -h apothiki -d prod -U tro
\q
```

Insure the swarm cluster is available.

For devl:

```
vagrant ssh devl-swarm-manager
docker node ls
```

for prod:

```
ssh jasmit@babyblue02
docker node ls
```

Make sure their is not a version of the container running.

```
./bin/doc_rm_all.sh
./bin/doc_ls_all.sh
exit
```
Clean the approrate files on NFSStorage.

```
rm /Volumes/NFSStorage/${ENVIRONMENT}/trobanking/logs/*
rm /Volumes/NFSStorage/devl/trobanking/reports/*
rm /Volumes/NFSStorage/devl/trobanking/stage/*
```

Edit the ansible script used for deploying the service. Make sure the hosts, image and mount values are correct.

### Create the new tables

```
cd /Users/jeff/devl/other_computer_projects/tro/src/models
psql -U tro -d test
\i securities.sql
\i invest_trans.sql

\dt tro.*
            List of relations
 Schema |      Name       | Type  | Owner
--------+-----------------+-------+-------
 tro    | accounts        | table | tro
 tro    | categories      | table | tro
 tro    | category_groups | table | tro
 tro    | category_types  | table | tro
 tro    | invest_trans    | table | tro
 tro    | securities      | table | tro
 tro    | transactions    | table | tro
(7 rows)
```

```
cd /Users/jeff/devl/other_computer_projects/tro_investing/ansible
vi playbooks/start_service.yaml
make start-service
```
