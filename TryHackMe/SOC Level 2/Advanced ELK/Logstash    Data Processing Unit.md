# Task 1    Introduction
Logstash is an open-source data processing engine that allows you to collect, enrich, and transform data from different sources. It is often used alongside other tools in the Elastic Stack, such as Elasticsearch and Kibana, to create a complete data processing and visualization pipeline. In this room, we will explore Logstash in-depth and how data from different sources can be ingested, parsed, normalized, and sent to various choice outputs.
#### Learning Objective
Some of the learning objectives this room will cover are:
- Overview of ELK stack
- Installing and configuring ELK stack
- Explore various Input, filter, and output plugins for Logstash
- How to use Grok plugin to parse and normalize unstructured data
#### Prerequisite
As this room is primarily focused on Logstash and only talks about the other two components briefly, its good to have explored the following rooms before starting:

- [Investigating with ELK](https://tryhackme.com/room/investigatingwithelk101)
- [Itsybitsy](https://tryhackme.com/room/itsybitsy)
##### Answer the questions below
##### Move to the next task.
```
No answer needed
```

---
# Task 2   Connecting with the Lab
#### Room Machine

Before moving forward, start the AttackBox by clicking on the `Start AttackBox` button on the top right of the room. Next, start the lab by clicking the `Start Machine` button. It will take 3-5 minutes to load properly. To access the lab via SSH, use the following credentials.  

|   |   |
|---|---|
|**Username**|analyst|
|**Password**|analystTHM|
|**IP**|10.10.44.124|
  
We will install Elasticsearch, Logstash, and Kibana in this room and configure them to work together. All important files are placed in `/home/tools/` directory. Once all three components are installed, the Kibana interface will be accessible over [10.10.44.124:5601](http://10.10.44.124:5601).

##### Answer the questions below
##### Connect with the lab.
```
No answer needed
```

---
# Task 3    Elasticsearch: Installation and Configuration
#### Elasticsearch

Elasticsearch is a distributed, open-source search and analytics engine that allows you to store, search, and analyze large volumes of data in real-time. It is built on top of Apache Lucene and provides a scalable solution for full-text search, structured querying, and data analysis.

In this room, we will use Elasticsearch to store data after being filtered/normalized by Logstash. It’s important to know how to install and configure Elasticsearch.

#### Installing Elasticsearch

Let’s go through the process of installing Elasticsearch. The latest installation instance is placed on the path `/home/tools/elasticsearch`.

Elasticsearch Installation

 `analyst@tryhackme:/home/tools/elasticsearch# ls elasticsearch.deb` 

Run the following command `dpkg -i elasticsearch.deb` as a root user to install Elasticsearch on the lab. It will take 1-2 minutes to get installed, as shown below:

**Note:** Make sure to change the user to root using the command `sudo su`

Elasticsearch Installation

 `root@tryhackme:/home/tools/elasticsearch# dpkg -i elasticsearch.deb  Selecting previously unselected package elasticsearch. (Reading database ... 319953 files and directories currently installed.) Preparing to unpack elasticsearch.deb ... Creating elasticsearch group... OK Creating elasticsearch user... OK Unpacking elasticsearch (8.8.0) ... Setting up elasticsearch (8.8.0) ... ................. Security autoconfiguration information... ................. ................. NOT starting on installation, please execute the following statements to configure elasticsearch service to start automatically using systemd  sudo systemctl daemon-reload  sudo systemctl enable elasticsearch.service ### You can start elasticsearch service by executing  sudo systemctl start elasticsearch.service ` 

When installing for the first time, security configuration will be displayed, including the default password for the elastic user; note this down as it will be used later.

![Shows Elasticsearch Configuration Information](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/1bcb00767a2585529eb8e2d05859e587.png)  

  

If all goes well, Elasticsearch will be installed on the host.

The following commands will be used to make the Elasticsearch service persistent so that it gets started whenever the server restarts.

Elasticsearch: Persistence

 `root@tryhackme:/home/tools/elasticsearch# systemctl enable elasticsearch.service Created symlink /etc/systemd/system/multi-user.target.wants/elasticsearch.service → /lib/systemd/system/elasticsearch.service. root@tryhackme:/home/tools/elasticsearch# systemctl start elasticsearch.service` 

#### Elasticsearch Status

Now that we have installed Elasticsearch successfully, let’s check its status to see if it's installed and running properly.

Elasticsearch: Status

 `root@tryhackme:/home/tools/elasticsearch# systemctl status elasticsearch.service ● elasticsearch.service - Elasticsearch      Loaded: loaded (/lib/systemd/system/elasticsearch.service; enabled; vendor preset: enabled)      Active: active (running) since Wed 2023-06-07 05:51:33 UTC; 4min 33s ago        Docs: https://www.elastic.co    Main PID: 3389 (java)       Tasks: 69 (limit: 4710)      Memory: 2.3G      CGroup: /system.slice/elasticsearch.service              ├─3389 /usr/share/elasticsearch/jdk/bin/java -Xms4m -Xmx64m -XX:+UseSerialGC -Dcli.name=server -Dcli.script=/usr/share/elastic>              ├─3465 /usr/share/elasticsearch/jdk/bin/java -Des.networkaddress.cache.ttl=60 -Des.networkaddress.cache.negative.ttl=10 -Djava>              └─3485 /usr/share/elasticsearch/modules/x-pack-ml/platform/linux-x86_64/bin/controller Jun 07 05:51:10 tryhackme systemd[1]: Starting Elasticsearch... Jun 07 05:51:33 tryhackme systemd[1]: Started Elasticsearch. ` 

This output shows the elasticsearch service has been successfully installed and running properly. 

Configuring Elasticsearch

We have successfully installed Elasticsearch on the Linux host. We will now make some changes to the configuration so that it’s accessible to other components as well.

#### Important Configurations

All important configuration files related to Elasticsearch can be found in the `/etc/elasticsearch` directory.

Elasticsearch: Directory

 `root@tryhackme:/home/tools/elasticsearch#cd /etc/elasticsearch/ root@tryhackme:/etc/elasticsearch# ls certs                              elasticsearch.keystore  jvm.options    log4j2.properties  roles.yml  users_roles elasticsearch-plugins.example.yml  elasticsearch.yml       jvm.options.d  role_mapping.yml   users  ` 

Go to this directory and explore the files and directories. These are important configuration files; some of them are explained below:

- `elasticsearch.yml`: This is the main configuration file for Elasticsearch. It contains various settings that determine the behavior of Elasticsearch, such as network configuration, cluster settings, node settings, and paths for data storage and logging. Modifying this file allows you to customize Elasticsearch according to your specific requirements.
    
- `jvm.options`: The `jvm.options` file contains JVM (Java Virtual Machine) configuration settings for Elasticsearch. It allows you to specify parameters related to memory allocation, garbage collection, and other JVM options. Adjusting these settings is crucial for optimizing Elasticsearch’s performance and ensuring efficient memory usage.
    
- `log4j2.properties`: The `log4j2.properties` file is the configuration file for Elasticsearch’s logging system, Log4j. It defines how Elasticsearch logs different types of messages and sets log levels for different components. You can modify this file to configure the log output format, log rotation, and other logging-related settings.
    
- `users`: The `users` file is used for configuring user authentication and authorization in Elasticsearch. It allows you to define users, roles, and their respective permissions. By managing this file, you can control access to Elasticsearch resources and secure your cluster.
    
- `roles.yml` and `roles_mapping.yml`: These files are used in conjunction with the `users` file to define roles and their mappings to users and privileges. Roles provide a way to group users and assign common permissions to them. The `roles.yml` file defines the roles and their privileges, while the `roles_mapping.yml` file maps roles to users.
    

Let’s open the `elasticsearch.yml` using the command `nano elasticsearch.yml` and go to the `Network` section, as shown below:

```c
# ----------------------------------------------------- Network -------------------------------------------------------#
# By default Elasticsearch is only accessible on localhost. Set a different
# address here to expose this node on the network:  network.host: 127.0.0.1
# By default Elasticsearch listens for HTTP traffic on the first free port it
# finds starting at 9200. Set a specific HTTP port here:  http.port: 9200 
# For more information, consult the network module documentation.#
```

In this section, we see the two variables `network.host` and `http.port`. Uncomment these two and change the value of the `network.host` variable to `127.0.0.1` . As we are installing all these components on the same host, therefore we will update the `network.host` to `127.0.0.1`. Once these changes are made, save the document and restart the Elasticsearch service using the following command.

Elasticsearch: Restart

 `root@tryhackme:/home/tools/elasticsearch#systemctl restart elasticsearch.service` 

Now that we have installed and configured Elasticsearch properly, let's move on to the next task and install the Logstash component.

##### Answer the questions below

##### What is the default port Elasticsearch runs on?
```
9200
```
##### What version of Elasticsearch we have installed in this task?  
![](Pasted%20image%2020251030191231.png)
```
8.8.1
```
##### What is the command used to check the status of Elasticsearch service?  
```
systemctl status elasticsearch.service
```
##### What is the default value of the network.host variable found in the elasticsearch.yml file?
Open the file and check the network section 
![](Pasted%20image%2020251030191509.png)

---
# Task 4    Logstash: Installation and Configuration
#### Installing Logstash



Let’s go through the process of installing Logstash. The latest installation instance is placed on the path `/home/tools/logstash`.

Logstash

```shell-session
root@tryhackme:/home/tools/logstash# ls
logstash.deb
```

Run the following command `dpkg -i logstash.deb` as a root user to install the logstash on the server. It will take 1-2 minutes to get installed, as shown below:

Logstash Installation

```shell-session
root@tryhackme:/home/tools/logstash# dpkg -i logstash.deb 
Selecting previously unselected package logstash.
(Reading database ... 321412 files and directories currently installed.)
Preparing to unpack logstash.deb ...
Unpacking logstash (1:8.8.0-1) ...
Setting up logstash (1:8.8.0-1) ...
```

If all goes well, Logstash will be installed on the host.

Logstash: Persistence

We will use the following commands to make the Logstash service persistent:

logstash: Persistence

```shell-session
root@tryhackme:/home/tools/logstash# systemctl daemon-reload
root@tryhackme:/home/tools/logstash# systemctl enable logstash.service
root@tryhackme:/home/tools/logstash# systemctl start logstash.service
```

#### Logstash Status

Now that we have installed Logstash successfully, let’s check its status to see if it's installed and running properly.

Logstash: Status

```shell-session
root@tryhackme:/home/tools/logstash# systemctl status logstash.service
● logstash.service - logstash
     Loaded: loaded (/lib/systemd/system/logstash.service; enabled; vendor pres>
     Active: active (running) since Wed 2023-06-07 18:29:12 UTC; 28s ago
   Main PID: 482871 (java)
      Tasks: 22 (limit: 4710)
     Memory: 280.7M
     CGroup: /system.slice/logstash.service
             └─482871 /usr/share/logstash/jdk/bin/java -Xms1g -Xmx1g -Djava.awt>

Jun 07 18:29:12 tryhackme systemd[1]: Stopped logstash.
Jun 07 18:29:12 tryhackme systemd[1]: Started logstash.
Jun 07 18:29:12 tryhackme logstash[482871]: Using bundled JDK: /usr/share/logst>
lines 1-12/12 (END)...skipping...
● logstash.service - logstash
     Loaded: loaded (/lib/systemd/system/logstash.service; enabled; vendor preset: enabled)
     Active: active (running) since Wed 2023-06-07 18:29:12 UTC; 28s ago
   Main PID: 482871 (java)
      Tasks: 22 (limit: 4710)
     Memory: 280.7M
     CGroup: /system.slice/logstash.service
             └─482871 /usr/share/logstash/jdk/bin/java -Xms1g -Xmx1g -Djava.awt.headless=true -Dfile.encoding=UTF-8 -Djruby.compile.invokedynamic=true -XX:+HeapDumpOnOutOfMemoryError -Dja>

Jun 07 18:29:12 tryhackme systemd[1]: Stopped logstash.
Jun 07 18:29:12 tryhackme systemd[1]: Started logstash.
Jun 07 18:29:12 tryhackme logstash[482871]: Using bundled JDK: /usr/share/logstash/jdk
```

#### Configuring Logstash

In a typical installation of Logstash, the `/etc/logstash` directory is the default location for important configuration files.

logstash: Directory

```shell-session
root@tryhackme:/etc/logstash# ls
conf.d  jvm.options  log4j2.properties  logstash-sample.conf  logstash.yml  pipelines.yml  startup.options
```

Here are some of the important files you may find in the `/etc/logstash` directory:

- `logstash.yml`: This is the main configuration file for Logstash. It contains global settings and options for Logstash, such as network settings, logging configurations, pipeline configuration paths, and more.
    
- `jvm.options`: This file contains the Java Virtual Machine (JVM) options for Logstash. You can use it to configure parameters like memory allocation, garbage collection settings, and other JVM-related options.
    
- `log4j2.properties`: Logstash uses the Log4j2 framework for logging. This file allows you to configure the logging behavior, including log levels, log outputs (such as console or file), log file locations, and more.
    
- `pipelines.yml`: If you are running multiple pipelines in Logstash, this file is used to define and configure them. It allows you to specify each pipeline's different inputs, filters, and outputs.
    
- `conf.d/`: This directory is often used to store individual pipeline configuration files. You can create separate configuration files within this directory, each defining a specific data processing pipeline. Logstash will load and process these configuration files in alphabetical order, so it’s common to prefix them with numbers to control the processing order.
    
- `patterns/`: This directory stores custom patterns that can be used in Logstash’s grok filter. Grok is a powerful pattern-matching and extraction tool in Logstash, and you can define your own patterns in separate files within this directory.
    
- `startup.options`: On some systems, you may find this file which contains additional options and arguments that can be passed to Logstash during startup.
    

Let’s open the logstash.yml using the command `nano logstash.yml` and go to the `Pipeline Configuration Settings` section, as shown below:

```c
# ---------------------------------------Pipeline Configuration Settings------------------------------------------
# Where to fetch the pipeline configuration for the main pipeline 
# path.config: 
# Pipeline configuration string for the main pipeline 
# config.string: # At startup, test if the configuration is valid and exit (dry run) 
# config.test_and_exit: false # Periodically check if the configuration has changed and reload the pipeline
# This can also be triggered manually through the SIGHUP signal
#
 config.reload.automatic: true
#
# How often to check if the pipeline configuration has changed (in seconds)
# Note that the unit value (s) is required. Values without a qualifier (e.g. 60) 
# are treated as nanoseconds.
# Setting the interval this way is not recommended and might change in later versions.
#
 config.reload.interval: 3s
#
 Show fully compiled configuration as debug log message
# NOTE: --log.level must be 'debug'
# config.debug: false
# When enabled, process escaped characters such as \n and \" in strings in the
# pipeline configuration files.
# config.support_escapes: false
```

There are two updates that we need to make. Uncomment both the following variables and change the value of `config.reload.automatic:` to `true`, as shown below:

1. config.reload.automatic: true
2. config.reload.interval: 3s

These changes will ensure Logstash looks at the configuration files every 3 seconds to see if there are any changes to the log sources which are being ingested.

Logstash: Restart

```shell-session
root@tryhackme:/etc/logstash# systemctl restart logstash.service
```

Now that we have installed and configured Logstash properly, let’s move on to the next task and install the Kibana component.

##### Answer the questions below

##### What is the configuration reload interval set by default in logstash.yml?
```
3s
```
##### What is the Logstash version we just installed?
```
8.8.1
```

---
# Task 5    Kibana: Installation and Configuration
#### Installing Kibana

![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/bbf55904395c6396c41a2c8187927797.svg)  

We have already explored the Kibana interface in the [InvestigatingwithELK](https://tryhackme.com/room/investigatingwithelk101) room. Let’s now go through the process of installing Kibana on the Ubuntu lab. The latest installation instance is placed on the path `/home/tools/kibana`.

Kibana

```shell-session
root@tryhackme:/home/tools/kibana# ls
kibana.deb
```

Run the following command `dpkg -i kibana` as a root user to install the Kibana on the server. It will take 1-2 minutes to get installed, as shown below:

Kibana Installation

```shell-session
root@tryhackme:/home/tools/kibana# dpkg -i kibana.deb 
Selecting previously unselected package kibana.
(Reading database ... 321252 files and directories currently installed.)
Preparing to unpack kibana.deb ...
Unpacking kibana (8.8.0) ...
Setting up kibana (8.8.0) ...
Creating kibana group... OK
Creating kibana user... OK
Created Kibana keystore in /etc/kibana/kibana.keystore
```

If all goes well, Kibana will be installed on the host.

#### Kibana: Persistence

We will use the following commands to make the Kibana service persistent.

Kibana: Persistence

```shell-session
root@tryhackme:/etc/kibana# systemctl daemon-reload
root@tryhackme:/etc/kibana# systemctl enable kibana.service
Created symlink /etc/systemd/system/multi-user.target.wants/kibana.service → /lib/systemd/system/kibana.service.
root@tryhackme:/etc/kibana# systemctl start kibana.service
```

#### Kibana Status

Now that we have installed Kibana successfully, let’s check its status to see if it's installed and running properly.

Kibana: Status

```shell-session
root@tryhackme:/etc/kibana# systemctl status kibana.service
● kibana.service - Kibana
     Loaded: loaded (/lib/systemd/system/kibana.service; enabled; vendor preset: enabled)
     Active: active (running) since Wed 2023-06-07 14:08:06 UTC; 36s ago
       Docs: https://www.elastic.co
   Main PID: 6251 (node)
      Tasks: 11 (limit: 4710)
     Memory: 388.5M
     CGroup: /system.slice/kibana.service
             └─6251 /usr/share/kibana/bin/../node/bin/node /usr/share/kibana/bin/../src/cli/dist

Jun 07 14:08:33 tryhackme kibana[6251]: [2023-06-07T14:08:33.621+00:00][INFO ][plugins-service] Plugin "cloudExperiments" is disabled.
Jun 07 14:08:33 tryhackme kibana[6251]: [2023-06-07T14:08:33.621+00:00][INFO ][plugins-service] Plugin "cloudFullStory" is disabled.
Jun 07 14:08:33 tryhackme kibana[6251]: [2023-06-07T14:08:33.621+00:00][INFO ][plugins-service] Plugin "cloudGainsight" is disabled.
Jun 07 14:08:33 tryhackme kibana[6251]: [2023-06-07T14:08:33.666+00:00][INFO ][plugins-service] Plugin "profiling" is disabled.
Jun 07 14:08:33 tryhackme kibana[6251]: [2023-06-07T14:08:33.799+00:00][INFO ][http.server.Preboot] http server running at http://localhost>
Jun 07 14:08:34 tryhackme kibana[6251]: [2023-06-07T14:08:34.006+00:00][INFO ][plugins-system.preboot] Setting up [1] plugins: [interactive>
Jun 07 14:08:34 tryhackme kibana[6251]: [2023-06-07T14:08:34.010+00:00][INFO ][preboot] "interactiveSetup" plugin is holding setup: Validat>
Jun 07 14:08:34 tryhackme kibana[6251]: [2023-06-07T14:08:34.054+00:00][INFO ][root] Holding setup until preboot stage is completed.
Jun 07 14:08:34 tryhackme kibana[6251]: i Kibana has not been configured.
Jun 07 14:08:34 tryhackme kibana[6251]: Go to http://localhost:5601/?code=475559 to get started.
```

#### Configuring Kibana

The `/etc/kibana` path typically contains the configuration files for Kibana, an open-source data visualization and exploration tool. Here are the commonly found files in the `/etc/kibana` directory:

Kibana: Directory

```shell-session
root@tryhackme:/etc/kibana# ls
kibana.keystore  kibana.yml  node.options
```

Two important files are explained below:

- **kibana.yml**: This is the main configuration file for Kibana. It contains various settings to customize Kibana’s behavior, such as the Elasticsearch server URL, server host and port, logging options, security configurations, and more. You can modify this file to tailor Kibana to your specific environment.
- **kibana.keystore**: This file securely stores sensitive configuration settings, such as passwords and API keys. The `kibana.keystore` file provides a safer alternative to storing sensitive information in plain text within the `kibana.yml` file. It is encrypted and can be managed using the `bin/kibana-keystore` command-line tool.

To configure Kibana, open the kibana.yml using the command `nano kibana.yml` and go to the `System: Kibana Server section`, as shown below:

```c
# =================== System: Kibana Server ===================
# Kibana is served by a back end server. This setting specifies the port to use.
server.port: 5601

# Specifies the address to which the Kibana server will bind. IP addresses and host names are both valid values.
# The default is 'localhost', which usually means remote machines will not be able to connect.
# To allow connections from remote users, set this parameter to a non-loopback address.
server.host: "0.0.0.0"

# Enables you to specify a path to mount Kibana at if you are running behind a proxy.
# Use the `server.rewriteBasePath` setting to tell Kibana if it should remove the basePath
# from requests it receives, and to prevent a deprecation warning at startup.
# This setting cannot end in a slash.
#server.basePath: ""
....
.........
...........
# =================== System: Elasticsearch ===================
# The URLs of the Elasticsearch instances to use for all your queries.
elasticsearch.hosts: ["http://localhost:9200"]

# If your Elasticsearch is protected with basic authentication, these settings provide
# the username and password that the Kibana server uses to perform maintenance on the Kibana
# index at startup. Your Kibana users still need to authenticate with Elasticsearch, which
# is proxied through the Kibana server.
#elasticsearch.username: "kibana_system"
#elasticsearch.password: "pass"
```

Uncomment the following two variables and make the changes to `server.host` as shown below:

- `server.port: 5601` => Kibana runs on port 5601 by default.
- `server.host: "0.0.0.0"` => This is important to note that; if the server IP is changed, it should be updated here. The server's IP does not change in a production environment; in that case, this parameter will not be changed often.

Once the changes are made, and the config file is saved, its time to restart the Kibana server using the following command:

Kibana: Restart

```shell-session
root@tryhackme:/etc/kibana# systemctl restart kibana.service
```

Open the browser, and go to [10.10.44.124:5601](http://10.10.44.124:5601); we will see a Kibana Interface. We will need to generate an enrollment token for the Kibana instance using the following command `/usr/share/elasticsearch/bin/elasticsearch-create-enrollment-token -s kibana`. It will show a randomly generated token. Enter the token in the space and press Enter. It will ask for the elastic credentials. There are the same credentials that were generated during the installation of Elasticsearch:

![Elasticsearch login panel](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/44668b7de60f049724b5b125335358ad.png)

Next, it will ask for the verification code, which can be obtained by running this command `/usr/share/kibana/bin/kibana-verification-code`

![Elasticsearch login panel](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/0ee717a97cf0c8e2f82fe98f990b30cc.png)

Congrats, ELK is installed properly:

![Kibana Welcome Interface](https://tryhackme-images.s3.amazonaws.com/user-uploads/5e8dd9a4a45e18443162feab/room-content/84579fd22101e079f9fd45ee4e467528.png)

Kibana can be used to visualize the logs that are parsed, and filtered from Logstash.

**Note:** As we are focused on Logstash in this room, please stop the Kibana service to avoid VM slowing down. Use the command `systemctl stop kibana.service` to stop Kibana.

##### Answer the questions below

##### What is the default port Kibana runs on?  
```
5601
```
##### How many files are found in /etc/kibana/ directory?  
```
3
```
##### Use the command `systemctl stop kibana.service` to stop Kibana.
```
No answer needed
```

---
# Task 6     Logstash: Overview
