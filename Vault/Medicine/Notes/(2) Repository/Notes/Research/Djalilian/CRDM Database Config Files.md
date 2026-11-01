---
Title: ""
Authors: ""
Month: ""
Year: ""
Publisher: ""
Event: ""
Location: ""
Type: ""
Status: ""
Group: Djalilian
DOI: ""
PMID: ""
PMCID: ""
Volume: ""
Issue: ""
Pages: ""
Created: "2024-02-14"
Date Created: ""
tags:
  - Miscellaneous/Notion
  - Research/Processes/Coding
  - Research/Processes/Data
  - Research
Project: "PACE"
---
**CRDM — Database Config Files**

**ldap.ora**

# LDAP.ORA Network Configuration File

\#DEFAULT_ADMIN_CONTEXT = "cn=world"

DEFAULT_ADMIN_CONTEXT = ""

DIRECTORY_SERVERS= (duhsoraldap.mc.duke.edu:389:636,duhsoraldap2.mc.duke.edu:389:636)

\#DIRECTORY_SERVERS=(duhsoraldap2.mc.duke.edu:389:636)

DIRECTORY_SERVER_TYPE = OID

**sqlnet.ora**

# sqlnet.ora Network Configuration File:

SQLNET.KERBEROS5_CC_NAME=OSMSFT://

SQLNET.KERBEROS5_CONF =c:\kerberos\krb5.conf

SQLNET.KERBEROS5_CONF_MIT = true

SQLNET.AUTHENTICATION_SERVICES=(KERBEROS5PRE)

# The following parameters were set by TOAD

NAMES.DIRECTORY_PATH=(LDAP, TNSNAMES, EZCONNECT)

NAMES.PREFERRED_SERVERS =

(ADDRESS_LIST =

(ADDRESS = (PROTOCOL = TCP)(HOST = duhsoraldap.mc.duke.edu)(PORT = 1575))

(ADDRESS = (PROTOCOL = TCP)(HOST = duhsoraldap2.mc.duke.edu)(PORT = 1575))

)

**krb5.conf**

[libdefaults]

default_realm = DHE.DUKE.EDU

[realms]

DHE.DUKE.EDU = {

kdc = dhe.duke.edu

}

[domain_realm]

dhe.duke.edu = DHE.DUKE.EDU

.dhe.duke.edu = DHE.DUKE.EDU

**Instructions in Python**

# Set up DSN (Data Source Name)

dsn_tns = cx_Oracle.makedsn('exndc-scan1.dhe.duke.edu', '1521', service_name='dsr_prod')

# Create the database connection

conn = cx_Oracle.connect(user='your_username', password='your_password', dsn=dsn_tns)

# Create a cursor object from the connection

cursor = conn.cursor()

# Execute a SQL query

cursor.execute('select * from bi_ace_views.pcor_rsh_enc_op_mv')

# Fetch the results

results = cursor.fetchall()

for row in results:

print(row)

# Don't forget to close the connection when done

cursor.close()

conn.close()

# Note: Replace 'your_username' and 'your_password' with your actual database credentials
