# TRO Investing - Bugs and Enhancements

## Bugs

## Enhancements

* Add cleanup of old logs and reports to the project code and the Makefile.

* Cut down the number of places needed to set the application version. (Currently at least 5)
    - Makefile_env
    - pyproject.toml
    - ansible/playbooks/start_test_service.yaml
    - ansible/playbooks/start_test_service.yaml
    - src/tro_investing/python/services/version.py


* Consolidate the three configuration files into one.


## Versions

### v26.1.0.0.1
* The '-e' option is causing problems with Docker. Switch to picking up the 'environment' in the program from the actual container environment.
* Added better reporting for failed database connections.
* The version number on the reports is 0.0.0


### v26.1.0.0.2

* The automatic additions to the securities table have the name and symbol switched.
* Change the reporting so that each proccesed file gets a seperate report.
* Don't produce a report if their is no new data. Just write a singe line to the log.
* Modify the logging so their is one log per day. Not just a single log.
* Move the swarm cluster commads out of ~/share in this project to the 'Docker Swarm' project.
* Add code to report and load any new securities.
* Change the logging so that status messages go to the log not the report.
* Convert to Pydantic for the configuration file.
* Correct the formant of the configfile so that Pydantic can correctly parse it.
* Add the remainder of the starting balances.
* Enhance the "As Of Balances script" to display the security names and totals.
* Add the actual starting balances to the invest_trans table.


### v26.1.0.0.3

* The failed insert exception was not caught or reported.
* The insert function for new categories is failing (missing DEFAULT keyword).
* Log a message if their are no new accounts, securities or categoris.


### v26.1.0.0.4: (testing)

* Config.py needs to pull ENVIRONMENT before it can proceed to Pydantic configuration.
* The bind mountpoints need to be consistent across all environments.
* Move the configuration setting to a single source of truth. A file in the etc directory.


### 26.1.0.0.5

## Bugs
* The make "clean" command is not working when you switch environments.

## Enhancements
* Switch the execution interval and total times to be configurable in the .env file.
* Processing files in message on report... add 'on host <hostname>'
* Add the VI packeage to the image.
* Redesign how the service is configured (again). Pass the parameters from the Makefile/playbook so that they can be changed withour rebuilding the container.
* Switch the execution interval and total times to be configurable in the .env file.
* If the database connection fails, Bail out immediatly with a helpful message.
