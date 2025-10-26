# Task 1     Challenge Scenario
Disclaimer

Based on real-world occurrences and past analysis, this scenario presents a narrative with invented names, characters, and events.

**Please note:** The phishing kit used in this scenario was retrieved from a real-world phishing campaign. Hence, it is advised that interaction with the phishing artefacts be done only inside the attached VM, as it is an isolated environment.
An Ordinary Midsummer Day...  

As an IT department personnel of SwiftSpend Financial, one of your responsibilities is to support your fellow employees with their technical concerns. While everything seemed ordinary and mundane, this gradually changed when several employees from various departments started reporting an unusual email they had received. Unfortunately, some had already submitted their credentials and could no longer log in.

You now proceeded to investigate what is going on by:

1. Analysing the email samples provided by your colleagues.
2. Analysing the phishing URL(s) by browsing it using Firefox.
3. Retrieving the phishing kit used by the adversary.
4. Using CTI-related tooling to gather more information about the adversary.
5. Analysing the phishing kit to gather more information about the adversary.  
    

Connecting to the machine

Start the virtual machine in split-screen view by clicking the green **Start Machine** button on the upper right section of this task. If the VM is not visible, use the blue **Show Split View** button at the top-right of the page. Alternatively, using the credentials below, you can connect to the VM via RDP.

|   |   |
|---|---|
|**Username**|damianhall|
|**Password**|Phish321|
|**IP**|10.10.15.207|

**Note:** The phishing emails to be analysed are under the _**phish-emails**_ directory on the Desktop. Usage of a web browser, text editor and some knowledge of the **grep** command will help.

##### Answer the questions below

##### Who is the individual who received an email attachment containing a PDF?
open each mail and check for pdf attachment 
![](Pasted%20image%2020251022224223.png)
```
William McClean
```
##### What email address was used by the adversary to send the phishing emails?
```
Accounts.Payable@groupmarketingonline.icu
```
##### What is the redirection URL to the phishing page for the individual Zoe Duncan? (defanged format)
check all the mails for the user , then save the html , file open the file using cat 
![](Pasted%20image%2020251022224832.png)
```
hxxp[://]kennaroads[.]buzz/data/Update365/office365/40e7baa2f826a57fcf04e5202526f8bd/?email=zoe[.]duncan@swiftspend[.]finance&error
```
##### What is the URL to the .zip archive of the phishing kit? (defanged format)
visit the domain with the directory(/data) which is available in the directory 
![](Pasted%20image%2020251022225709.png)

##### What is the SHA256 hash of the phishing kit archive?
download the Update365.zip file , use the sha256sum filename to get the hash 
```
ba3c15267393419eb08c7b2652b8b6b39b406ef300ae8a18fee4d16b19ac9686
```
##### When was the phishing kit archive first submitted? (format: YYYY-MM-DD HH:MM:SS UTC)
use virustotal with the hash details-> history 
```
2020-04-08 21:55:50 UTC
```
##### When was the SSL certificate the phishing domain used to host the phishing kit archive first logged? (format: YYYY-MM-DD)
```
2020-06-25
```
##### What was the email address of the user who submitted their password twice?
In the link `http://kennaroads.buzz/data/` except the zip file one more directory is there so check all those dir and file you will find  a file which contains the stolen credentials , check for the details which entered twice 
![](Pasted%20image%2020251022230905.png)

##### What was the email address used by the adversary to collect compromised credentials?
Unzip the downloaded file , check for the file submit.php , where you will the find the email of the attacker 
```
m3npat@yandex.com
```
##### The adversary used other email addresses in the obtained phishing kit. What is the email address that ends in "@gmail.com"?
I found the mail in the file updat.cmd 
```
jamestanner2299@gmail.com
```
##### What is the hidden flag?
Check for all the files in the phishing link , but while vising the dir `http://kennaroads.buzz/data/Update365/office365/*` it is showing error , according to the hint i changed the url to `http://kennaroads.buzz/data/Update365/office365/flag.txt`
![](Pasted%20image%2020251022232557.png)
Then decode the base64 encoded , reverse the string to get the correct flag 
![](Pasted%20image%2020251022232833.png)
```
THM{pL4y_w1Th_tH3_URL}
```
