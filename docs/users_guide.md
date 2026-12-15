# TRO Investing - User\'s Guide

This application is currently designed to pick up any spreadsheets (files with a \*.xslx extension) from the stage directory. It will pickup and process multiple files. The files are renamed with a .bkp extension after processing. (The stage directory can be overridden by setting a parameter in the configuration file.)

## Monthly processing

You probably want to process more than the previous months data. It depends on if you have modified any transactions from prior months. For documentation purposes, we will process the proceding 12 months.

### Backup the starting data

Before starting a new month, run a full export of the data as it currently stands.

Sign on to enki.

Change to the correct directory:

`cd /Users/jeff/prod/Postgres/local/bin`

Execute the script to perform the export:

`./export.sh`

Verify the results:

```
cd '/Volumes/SharedSpace/'
view prod_xxx.dmp
```
Use File Manager to move the file to /ApothikiBackups/ApothikiExports

Delete any exports more than 6 months old.


(This step can be eliminated once the automatted backups for TRO are in place.)


### On Ninkasi - export the new data

Run Quicken and select the following options:

- Reports
- My saved reports and graphs
- The real oracle
- Banking Transactions
- Select the icon to customize the report.
- Modify the dates to include the previous 12 months.
- Generate the report.
- Click the icon and chose to export to excel workbook.
- Save the spreadsheet to the TROStage shared space on Synology.

# jasmit


### On the application server - load the data

Verify the spreadsheet is in the correct directory with the xlsx extension:

`ll '/Volumes/SharedSpace/TROStage/<environment>'`

Use the makefile to run the application:

```
cd ~/devl/other_computer_projects/troload/src/troloadbank/
make docker-run
```

Review the log files from the load. If their are problems that can be corrected via Quicken, do so and start over at 'Monthly Processing'.

### Check balances

Chage to the sql directory and run the balances queries. (Be sure to adjust the dates in the SQL!)

```
cd /Users/jeff/devl/TRO/src/tro/sql
psql -d devl -U tro_ro
\i as_of_balances_query.sql
\i as_of_total_query.sql
```

Go back to Quicken and select the following options:

- Reports
- My saved reports and graphs
- The real oracle
- Ending account balances
- Select the icon to customize the report.
- Modify the end date.
- Generate and print the report.

If the balances dont match, determine why.
