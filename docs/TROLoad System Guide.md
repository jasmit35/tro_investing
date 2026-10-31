# TRO Load System Guide


## Deploying a release to test


### Pre-deployment setup

Use the Makefile to build an image with the tag we want.

Push the image to Docker Hub (To be rplaced by me personal repo)



### Pre-deployment check

Check that all the code in the development environment has been checked into git on Synology using the correct testing branch.

Correct any problems with the push.












Make sure the docker image has been recorded:

    * troloadbank - 2025.1.0
    * troloadtrans -
    * trload???? -

and pushed to docker.hub

Make sure all of the severs in the target swarm have the /Volume/synology_nfs directory available. If not go to the instructions for the hardware and get it set up.

## Deploying a release to Prod

### Pre-deployment prep


### Pre-deployment check

Check that the code development environment has been checked into git on Synology using the Master branch and the correct tag.


## Container Deployment ##

Clean up the NFS storage on the target platform.

Insure the test_swarm is available.

```
vagrant ssh test-manager-1
```

Check that a version of the container is not already running.

```
vagrant ssh test-manager-1
cd share
sudo ./doc_ls_all.sh

> ID        NAME      IMAGE     NODE      DESIRED STATE   CURRENT STATE   ERROR     PORTS
```

Use the ansible script to perform the deployment.

Enki:

```
cd ~/devl/troload/ansible
make PLAYBOOK=troloadbank_deploy_service HOSTS=test_swarm, check
make PLAYBOOK=troloadbank_deploy_service HOSTS=test_swarm, run-on-hosts
```

Check the deployed container.

test-manager-x:

```
cd share
sudo ./doc_ls_all.sh

```

If the listing shows only one container per node with a staus of "running" then skip to the next section. Otherwise start debugging.


## Release notes

Domdumet the major goal of a release but more imporatantly the release tag.



#  EOD  #
