# Task 1     Just another day as a SOC Analyst
![](https://tryhackme-images.s3.amazonaws.com/user-uploads/5c549500924ec576f953d9fc/room-content/c91d2c9c87ca3363e7386033ed327839.png)  

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation.   

Investigate the email sample to determine if it is legitimate. 

Deploy the Machine

Deploy the machine attached to this task; it will be visible in the split-screen view once it is ready.

If you don't see a virtual machine automatically appear, click the Show Split View button.

**Tip**: Open the EML file with Thunderbird. To do so, **right-click** on the `challenge.eml` file and select **Open With Other Application**. From there, scroll down to select **Thunderbird Mail** and click **Open**. It may take a few moments to open the application. You will then see the email and its contents appear in the app.

![Right-click window on the eml file](https://tryhackme-images.s3.amazonaws.com/user-uploads/6490641ea027b100564fe00a/room-content/94dfe6b382c9f66853114ec75d630df1.png) ![Application selection for Thunderbird](https://tryhackme-images.s3.amazonaws.com/user-uploads/6490641ea027b100564fe00a/room-content/0db9298e59de2993f12869bbab967629.png)  

##### Answer the questions below

##### What is the **Transfer Reference Number** listed in the email's **Subject**?
![](Pasted%20image%2020251022214710.png)
```
09674321
```
##### Who is the email from?
```
Mr. James Jackson
```
##### What is his email address?
```
info@mutawamarine.com
```
##### What email address will receive a reply to this email? 
```
info.mutawamarine@mail.com
```
##### What is the Originating IP?
view -> page source or `CTRL + U` 
![](Pasted%20image%2020251022215024.png)
```
192.119.71.157
```
##### Who is the owner of the Originating IP? (Do not include the "." in your answer.)
I used whois command to get the details but no use , then i used the online site mxtoolbox.com
![](Pasted%20image%2020251022220017.png)
```
Hostwinds LLC
```
##### What is the SPF record for the Return-Path domain?
copy and paste the email header in the mxtoolbox email header analyzer , then you will get the both SPF and DMARC records 
![](Pasted%20image%2020251022221111.png)
```
v=spf1 include:spf.protection.outlook.com -all
```
##### What is the DMARC record for the Return-Path domain?
```
v=DMARC1; p=quarantine; fo=1
```
##### What is the name of the attachment?
```
SWT_#09674321____PDF__.CAB
```
##### What is the SHA256 hash of the file attachment?
Save the file  , `sha256sum filename`  
![](Pasted%20image%2020251022221527.png)
```
2e91c533615a9bb8929ac4bb76707b2444597ce063d84a4b33525e25074fff3f
```
##### What is the attachments file size? (Don't forget to add "KB" to your answer, **NUM KB**)
search for the hash in virustotal 
![](Pasted%20image%2020251022221827.png)
```
400.26 KB
```
##### What is the actual file extension of the attachment?
observe the virustotal clearly it reveals the actual file extension
```
rar
```
