# Task 1    Introduction
Phishing remains one of the most common and effective ways for attackers to gain initial access to target systems. To counter this, defenders can deploy a variety of tools and controls designed to protect users from malicious emails.

The MITRE ATT&CK Framework describes [Phishing for Information](https://attack.mitre.org/techniques/T1598) as the attempt to trick targets into divulging information.

In this room, you’ll learn about various security measures organizations can implement to prevent, detect, and mitigate phishing threats.
## Learning Objectives

- Understand core email security controls (SPF, DKIM, DMARC, S/MIME)
- Analyze SMTP network traffic and email content
- Explore anti-phishing protection measures
## Optional Prerequisites

- Cover [Phishing](https://tryhackme.com/room/phishingyl) to gain an overview of phishing campaigns
- Check out [Phishing Analysis Fundamentals](https://tryhackme.com/room/phishingemails1tryoe) to learn common phishing types

##### Answer the questions below
##### I understand the learning objectives and am ready to learn about phishing prevention!
```
No answer needed
```

---
# Task 2    Sender Policy Framework (SPF)
Dmarcian, a platform dedicated to helping organizations protect email domains from phishing, defines the **Sender Policy Framework** ([**SPF**](https://dmarcian.com/what-is-spf/)) as follows:

“Sender Policy Framework (SPF) is used to authenticate the sender of an email. With an SPF record in place, Internet Service Providers can verify that a mail server is authorized to send email for a specific domain. An SPF record is a DNS TXT record containing a list of the IP addresses that are allowed to send email on behalf of your domain.”

Let's take a look at a workflow diagram for SPF

![A visual workflow diagram for the Sender Policy Framework (SPF) showing an email being sent, the recipient email server looking up the SPF record from the DNS server, and either authenticating it or rejecting it.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759814016781.svg)

So, in essence, when an email is sent, the receiving mail server checks the domain's SPF record to verify whether the sending server is authorized to send messages on behalf of that domain. The delivery of the email (intended action) is based on the result of the SPF record verification.

|Verification Result|Intended Action|
|---|---|
|Pass, Neutral, None|Accept (Allow and process the email)|
|SoftFail, PermError|Flag (Mark as suspicious but allow)|
|Fail, TempError|Reject (Immediately discard the email)|

##   
SPF Records

Let's take a look at a sample SPF record and break down its format. Further information on SPF Record Syntax can be found [here](https://dmarcian.com/spf-syntax-table/).

`v=spf1 ip4:127.0.0.1 include:_spf.google.com -all`

- `v=spf1` Signifies the start of the SPF record
- `ip4:127.0.0.1` Specifies which IP can send mail (IPv4 in this case)
- `include:_spf.google.com` Specifies which domain can send mail
- `-all` Non-authorized emails will be rejected

## Tools

The **[SPF Surveyor](https://dmarcian.com/spf-survey/)** tool from dmarcian enables us to gain a visual look at DNS records. It also helps ensure the record uses the correct syntax.

Let's take a look at **TryHackMe**'s SPF record as an example.

![A screenshot of tryhackme.com's SPF record taken from the demarcian SPF surveyor tool. The record shows the domains that are allowed to send emails on behalf of TryHackMe.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759814814615.svg)

You may notice that no IP addresses are visibly present in the main record, but three domains are listed. In this case, all IP addresses authorized by the domains will be recognized as legitimate senders.

- `_spf.google.com`
- `email.chargebee.com`
- `7168674.spf05.hubspotemail.net`

**Google Admin Toolbox** [**Messageheader**](https://toolbox.googleapps.com/apps/messageheader/) allows you to analyze delivery details using an email's full header. It shows various record results, including SPF. Check out the example below, which shows the SPF record as `softfail with IP Unknown!`. A `SoftFail` means the sending mail server is not listed as an authorized sender, but the receiving server will still accept the email and flag it as suspicious. In this case, the sending IP address could not be verified.

![The results of analyzing a mock email header using Google Admin Toolbox Messageheader in which the SPF record comes back as a softfail.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759814814606.svg)

##### Answer the questions below

##### Based on TryHackMe's SPF record above, how many domains are authorized to send email on its behalf?
```
3
```
##### What is the intended action of an email that returns a `SoftFail` verification result?
```
flag
```

---
# Task 3   DomainKeys Identified Mail (DKIM)
**DomainKeys Identified Mail** (**[DKIM](https://dmarcian.com/what-is-dkim/)**) is defined as follows:

“DKIM stands for DomainKeys Identified Mail and is used for the authentication of an email that’s being sent. Like SPF, DKIM is an open standard for email authentication that is used for DMARC alignment. A DKIM record exists in the DNS, but it is more complex than SPF. DKIM’s advantage is that it can survive forwarding, which makes it superior to SPF and a foundation for securing your email.”

Having a look at the workflow diagram for DKIM

![A visual workflow diagram for the DomainKeys Identified Mail (DKIM) showing a private key signing an email message, the email server retrieving the public key from the DNS server, a key match, and delivery to the recipient's inbox.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759815078151.svg)

Let's break it down. When an email is sent, the sending mail server uses a private key to add a digital signature to the email. The receiving server retrieves the public key from the domain's DKIM record to verify that the message truly came from the domain. If the signature matches, the email is authentic; otherwise, it may be flagged or rejected.
## DKIM Records

Here is a sample DKIM record, along with its components.

`v=DKIM1; k=rsa; p=<public_key>`

- `v=DKIM1` Specifies the version of DKIM being used (optional)
- `k=rsa` The key type. The RSA encryption algorithm is standard
- `p=` This is the public key that will be matched to the private key to verify the DKIM signature

Note: _DKIM record formats vary and may include other tags depending on the mail provider or implementation._

Dmarcian has some great [resources](https://dmarcian.com/dkim-selectors/) if you wish to learn further about DKIM. You can also check out their [DKIM Record Checker](https://dmarcian.com/dkim-inspector/) and [Validator](https://dmarcian.com/dkim-validator/).

**Sample Spam Email Header**

The image below is a snippet of an email header that was marked as spam with a DKIM result of `permerror`, indicating a permanent failure in DKIM verification. This could be the result of an invalid signature, a missing or incorrect DNS record, a forwarding server making a modification, or a misconfiguration in DKIM setup.

**![A sample email header showing a dkim=permerror (no key for signature) to indicate that the DKIM check failed.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759815967486.svg)**

##### Answer the questions below

##### Based on the sample header above, what is the reason for the `permerror`?
```
no key for signature
```

---
# Task 4    Domain-Based Message Authentication, Reporting, and Conformance (DMARC)
**Domain-Based Message Authentication, Reporting, and Conformance** ([**DMARC**](https://dmarcian.com/getting-started-with-dmarc/)) is defined as follows: 

“DMARC, an open source standard, uses a concept called alignment to tie the result of two other open source standards,  SPF (a published list of servers that are authorized to send email on behalf of a domain) and DKIM (a tamper-evident domain seal associated with a piece of email), to the content of an email.”

This means that DMARC ensures the sender's domain matches the domains verified by SPF and DKIM. If the alignment fails, DMARC instructs the recipient server on how to handle the email based on a policy specified in the record.

## DMARC Records

Here is a breakdown of a DMARC record and its components. 

`v=DMARC1; p=quarantine; rua=mailto:postmaster@website.com`

- `v=DMARC1`: The version of DMARC (required)
- `p=quarantine` The DMARC policy (quarantine = move to the spam folder)
- `rua=mailto:postmaster@website.com` An optional tag. In this case, aggregate reports will be sent to the email specified

Here is some [further reading](https://dmarcian.com/what-is-a-dmarc-record/) about DMARC records if you're interested in learning more. 

## Domain Checker

Another great [tool](https://dmarcian.com/domain-checker/) by dmarcian that inspects DMARC, SPF, and DKIM records to identify any issues. Let's try it out on `microsoft.com`.

In the screenshot below, you can see that `microsoft.com` passed all the checks. Clicking the details will allow you to examine each record and policy more closely. As shown in the record below, all emails that fail the DMARC check will be rejected based on the `p=reject` policy tag.

![The result of running microsoft.com against demarcian's domain checker. Microsoft.com passed the DMARC, DKIM, and SPF checks. The DMARC record details are expanded, showing the DMARC record.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759817024989.svg)

##### Answer the questions below
##### Which DMARC policy provides the greatest amount of protection by blocking emails that fail the DMARC check?
```
p=reject
```

---
# Task 5    Secure/Multipurpose Internet Mail Extensions (S/MIME)
**Secure/Multipurpose Internet Mail Extensions** ([**S/MIME**](https://learn.microsoft.com/en-us/exchange/security-and-compliance/smime-exo/smime-exo)) is a standard protocol for sending digitally signed and encrypted messages.
The two main components and security features of S/MIME are:
**Digital Signatures**

- Authentication: Confirms the sender's identity through their digital certificate
- Non-repudiation: Ensures the sender cannot deny sending the message
- Data Integrity: Detects any changes to the message after it's signed
**Encryption**

- Confidentiality: Keeps the content private and readable only by the intended recipient
- Data Integrity: Detects any changes during message transmission

Using [Public Key Cryptography](https://www.ibm.com/docs/en/ztpf/1.1.2025?topic=concepts-public-key-cryptography), S/MIME guarantees data integrity and non-repudiation. 

- If Bob wishes to use S/MIME, then he'll need a digital certificate. This digital certificate will contain his public key. 
- With this digital certificate, Bob can "sign" the email message with his private key. 
- Mary can then decrypt Bob's message with Bob's public key. 
- Mary will do the same (send her certificate to Bob) when she replies to his email, and Bob will complete the same process on his end.
- Both Bob and Mary will now have each other's certificates for future correspondence.

Check out the graphic below for a visual representation of how public key cryptography works.

![A visual flow through of public key cryptography in which Bob sends a plaintext message, it is encrypted by his private key, then decrypted with his public key so the plaintext can be read by Mary.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1759817313133.svg)

##### Answer the questions below
##### Which S/MIME component ensures that only the intended recipient can read the contents of an email message?
```
Encryption
```

---
# Task 6    Analyzing SMTP Responses
In this task, you will analyze a PCAP file with SMTP traffic. Some familiarity with traffic analysis using [Wireshark](https://tryhackme.com/room/wireshark) will be helpful, as well as knowledge of [SMTP Wireshark filters](https://www.wireshark.org/docs/dfref/s/smtp.html) and [status codes](https://www.mailersend.com/blog/smtp-codes).

Go ahead and deploy the machine attached to this task. It will appear in the split-screen view when it’s ready. Then, open the `traffic.pcap` file on the Desktop to begin your examination.
### Virtual environment set up is complete

All machine details can be found at the top of the page.
Target machine![Machine info](https://tryhackme.com/static/media/info.d83e09d73991b8e93198f00b52c8409b.svg)

Status:On

##### Answer the questions below

##### Which Wireshark filter can you use to narrow down your results based on SMTP response codes?
```
smtp.response.code
```
##### How many packets in the capture contain the SMTP response code `220 Service ready`?
```
19
```
##### One SMTP response indicates that an email was blocked by `spamhaus.org`. What response code did the server return?
search for the string `spamhaus.org` ![](Pasted%20image%2020251022211239.png)
```
553
```
##### Based on the packet from the previous question, what is the full `Response code:` message?
click on the packet , expand the SMTP protocol  
![](Pasted%20image%2020251022211636.png)
```
Requested action not taken: mailbox name not allowed (553)
```
##### Search for response code `552`. How many messages were blocked for presenting potential security issues?
![](Pasted%20image%2020251022211905.png)
```
6
```

---
# Task 7    Inspecting Emails and Attachments
In this task, you'll move beyond SMTP status codes and responses and begin analyzing SMTP traffic using the same traffic capture from the task above. You will utilize the **Internet Message Format** ([**IMF**](https://www.wireshark.org/docs/dfref/i/imf.html)) to examine the inner details of emails, such as sender and recipient fields, content type, and attachments.

##### Answer the questions below

##### How many SMTP packets are available for analysis?
![](Pasted%20image%2020251022212439.png)
```
512
```
##### What is the name of the attachment in packet `270`?
![](Pasted%20image%2020251022212648.png)
```
document.zip
```
##### According to the message in packet `270`, which Host IP address is not responding, making the message undeliverable?
![](Pasted%20image%2020251022212824.png)
```
212.253.25.152
```
##### By filtering for `imf`, which email client was used to send the message containing the attachment `attachment.scr`?
![](Pasted%20image%2020251022213046.png)
```
Microsoft Outlook Express 6.00.2600.0000
```
##### Which type of encoding is used for this potentially malicious attachment?
```
base64
```

---
# Task 8    How Organizations Stop Phishing
Now that you've explored how emails are authenticated through mechanisms like SPF, DKIM, and DMARC, and analyzed real SMTP traffic and message contents, let's explore some modern solutions that enhance email security and reduce phishing risks.
## Technical Defenses
Modern email systems employ various technical controls to help detect and block phishing messages before they reach users.
- [**Email Filtering**](https://www.spamhaus.org/resource-hub/ip-domain-reputation/): Provides filtering based on IP and domain reputation, allowing for blocking or quarantining of suspicious messages.
- [**Secure Email Gateways**](https://www.cloudflare.com/learning/email-security/secure-email-gateway-seg/) (SEGs): Scan messages to detect impersonation attempts, spoofing, and other phishing techniques that other filters might miss.
- [**Link Rewriting**](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about): Replaces suspicious or unknown URLs with safe, redirected ones, giving the system time to scan and verify the link.
- [**Sandboxing**](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-about): Isolates and tests suspicious links or attachments in a secure, virtual environment to check for malicious behavior.
## User-Facing Tools & Training
Even with strong technical defenses in place, some phishing emails will inevitably reach users. Giving users clear visual cues and education is essential.
- **Trust & Warning Indicators**: Modern email platforms display visual cues to help users understand if a message is safe. A banner may read “External Sender,” “Suspicious Link,” or signify that a message is from a trusted organization or sender. 
- **Phishing Reporting**: Easy, in-email reporting options that let users quickly report suspicious messages.
- **User Awareness Training**: Train employees on identifying phishing attempts, social engineering tactics, and safe email practices.
- **Phishing Simulation Exercises**: Run controlled phishing campaigns to test and reinforce employee training.

![A composition of two images signifying user-facing tools to prevent phishing. The left is a KnowBe4 pop-up that occurs when clicking a simulated phishing email link. The second is a mock email displaying warnings for the sender's domain being active for a short period and originating outside the user's organization.](https://tryhackme-images.s3.amazonaws.com/user-uploads/616945d482ef350052080da1/room-content/616945d482ef350052080da1-1760010317952.svg)

##### Answer the questions below

##### A security team wants to implement a control to detect hidden malware inside email attachments.  
##### They need a way to analyze suspicious files without risking infection on real systems.  
##### Which protective technique would allow them to observe a file's behavior safely?
```
Sandboxing
```

---
# Task 9    Conclusion
In this room, you explored how technologies like SPF, DKIM, DMARC, and S/MIME work together to authenticate email and protect users against phishing. You then learned how to interpret SMTP response codes and analyze SMTP traffic to understand how email servers handle messages. Finally, you examined the tools and technologies organizations use to detect and prevent phishing attempts, combined with user-focused awareness and reporting mechanisms.
Explore the rooms below to expand your understanding of phishing.

- Check out [Phishing Emails in Action](https://tryhackme.com/room/phishingemails2rytmuv) to learn about investigating suspicious emails.
- Cover [Phishing Analysis Tools](https://tryhackme.com/room/phishingemails3tryoe) for an overview of the tools available for email investigation.

##### Answer the questions below
##### Complete the room and continue on your cyber learning journey!
