# Calendar and emails

## Calendar & Emails

### Connection Options

**Note:** Accounts are managed under **Settings → Apps preferences**. This page only appears if your role has the **User Apps** permission.

#### Google Account (Gmail & Google Calendar)
1. Go to **Settings → Apps preferences** and open the **Accounts** tab
2. Click **Connect with Google**. If you already have an account connected, open **Gmail and Calendar** in the **Apps** tab instead and click **Connect with Google**, or **Add account** if a Google account is already connected
3. Authorize Loyally to access your Gmail and Google Calendar

6. Your emails and calendar events will start syncing automatically

#### Microsoft Account (Outlook & Microsoft Calendar)
1. Go to **Settings → Apps preferences** and open the **Accounts** tab
2. Click **Connect with Microsoft**. If you already have an account connected, open **Outlook** in the **Apps** tab instead and click **Connect with Microsoft**, or **Add account** if a Microsoft account is already connected
3. Authorize Loyally to access your Outlook and Microsoft Calendar

6. Your emails and calendar events will start syncing automatically

#### IMAP/SMTP/CalDAV Setup (Other Providers)
For other email and calendar providers:
1. Go to **Settings → Apps preferences**, open the **Accounts** tab and click **Connect via IMAP/SMTP** (or open **IMAP** in the **Apps** tab and click **Connect via IMAP/SMTP**, or **Add account** if an IMAP account is already connected)
2. Configure IMAP settings to sync incoming email and SMTP settings to send email
3. Configure CalDAV settings for calendar. You can set up any combination of the three
4. Click **Save**. Loyally tests the connection before saving it

**Note:** **Self-hosting on an internal network**: By default, Loyally refuses outbound connections to private/internal IP addresses (SSRF protection). If your mail, calendar or identity provider server runs on a local/private IP (e.g. an on-premise server on a LAN), connections to it will be blocked. To allow them, list the hostnames or IP literals in the following environment variable on the server:

```
OUTBOUND_HTTP_ALLOWED_INTERNAL_HOSTS=mail.internal,keycloak,192.168.1.10
```

Entries are matched on the hostname only (`keycloak`, not `http://keycloak:8080/realms/…`), without wildcards. Every other outbound request (HTTP workflow actions, webhooks, SSO and IMAP/SMTP/CalDAV connections) stays protected, and even an allowed host can never reach the cloud metadata address range. Set it to `*` to disable the protection entirely, which is only appropriate on trusted, isolated networks. If you previously set `OUTBOUND_HTTP_SAFE_MODE_ENABLED=false`, remove it: while it is set, the protection stays fully off and the list is ignored.

#### Multiple Mailboxes
- **Unlimited Accounts**: Connect multiple email accounts per user
- **Sender Selection**: Choose which account sends each email you write in Loyally
- **Sync Settings**: Configure different settings per mailbox

**Tip:** To bring in a shared address or an alias without its own login, such as support@domain.com, create an email channel and forward the address to the forwarding address Loyally gives you.

### Email Configuration

#### Message Visibility
Choose different levels of visibility for your emails:

- **Metadata**: Share only basic information (participants and timestamp)
- **Subject and metadata**: Share subject line along with metadata
- **Everything**: Share subject, body and attachments

#### Contact Auto-Creation
- **Sent and Received**: Create contacts for people you've sent emails to and received emails from
- **Sent**: Create contacts only for people you've sent emails to
- **None**: No automatic contact creation
- **Note**: By default, internal emails (where all participants share your domain) are not synced to protect privacy

**Note:** When enabled, contacts are automatically linked to their Company records based on their email domain. If the company doesn't exist yet, Loyally creates it for you.

**Note:** **Syncing internal emails**: The "internal emails not synced" behavior is the default, but it can be turned off:
1. Go to **Settings → Communication**
2. Enable the **Sync Internal Emails** toggle to include emails where all participants share the same domain

This is a workspace-wide setting (useful for universities or shared-domain organizations).

#### Control which emails get synced with Message Folder Selection
Control which email folders sync with Loyally:
1. Go to **Settings → Apps preferences**, open the **Accounts** tab and select your connected email account
2. In the **Emails** tab, under **Import**, choose:
   - **Everything**: Import all emails
   - **Some folders**: Import only the folders or labels you select, such as Inbox, Sent or custom folders

Trash and Spam (Junk) folders are never imported.

This gives you precise control over which emails appear in your CRM without syncing everything.

**What Gets Synced:**
- **External Emails**: All emails with external contacts from selected folders
- **Internal Emails**: Not synced by default (same domain emails remain private). Turn on **Sync Internal Emails** under **Settings → Communication** to include them workspace-wide.
- **Attachments**: Imported with each email and shown in the thread

**Note**: We don't provide a CC email address for selective syncing. Instead, use the Message Folder feature above to achieve the same level of control over which emails sync with Loyally.

### Calendar Configuration

#### Event Visibility
Choose what will be visible to other users in your workspace:
- **Everything**: The whole event's details will be shared with your team
- **Metadata**: Only date and participants will be shared with your team

#### Contact Auto-Creation for Meetings
- **Auto-creation** on: Automatically create contacts for meeting participants not in your CRM
- **Auto-creation** off: Only link meetings to existing contacts

**Note:** When enabled, contacts are automatically linked to their Company records based on their email domain. If the company doesn't exist yet, Loyally creates it for you.

#### Control which events get synced
- **Sync calendar**: Pause or resume importing events from this account
- **Exclude private events**: Don't import events marked as private

**What Gets Synced:**
- **Meetings**: Calendar events with external participants
- **Contact Linking**: Events automatically linked to CRM records
- **Team Events**: Shared calendar visibility

### Sync Frequency

**Real time for Google and Microsoft**: After the initial import, Google and Microsoft notify Loyally as soon as an email or calendar event changes, so updates appear right away.

**Every 5 minutes for other providers**: Accounts connected via IMAP/SMTP/CalDAV are checked for new emails and events every 5 minutes.

**Note:** **Initial sync timing**: Calendar sync completes quickly (usually within minutes), while email sync takes longer for large mailboxes. Loyally imports emails at approximately **400 messages per minute** (limited by Gmail API rate limiting), so a mailbox with 10,000 emails takes about 25 minutes. Don't worry if you see contacts from calendar events appearing before your email contacts; this is normal behavior.

## Mailbox

### Before you start

To connect your email accounts and configure sync settings, visit Email & Calendar Setup.

### How Email Integration Works

Loyally automatically links emails from your connected mailboxes to the relevant CRM records, keeping all communication history in one place.

#### Objects Where Emails Can Be Found

Email conversations appear in three main objects:

- **People**: View all emails exchanged with a specific contact
- **Companies**: See all emails related to a company and its employees
- **Opportunities**: Access email threads related to the company linked to the opportunity. Email threads from individual people on the opportunity are not shown yet.

#### Viewing Email Threads

1. **Navigate to a Record**: Go to any Person, Company, or Opportunity record
2. **Select the Messages Tab**: Click on the `Messages` tab to view synced emails
3. **Open an Email Thread**: Click on any email to open and read the full conversation
4. **Browse History**: Scroll through the complete email history with that contact

### What You'll See

#### Email Thread View
When you open an email thread, you can:
- **Read Full Conversations**: See the complete email exchange
- **View Participants**: See all people involved in the email thread
- **Check Timestamps**: Know exactly when each email was sent
- **Access Context**: Understand the full communication history

#### Email Visibility
Depending on your mailbox settings, you might see:
- **Everything**: Complete email text, details and attachments
- **Subject and metadata**: Subject line, sender, recipient, and timestamp
- **Metadata**: Basic information without email content

### Email Sync Behavior

#### Sync Rate
Loyally imports emails at approximately **400 messages per minute**. This rate is currently limited by Gmail API rate limiting (and applies similarly to other providers).

For reference:
- 1,000 emails → ~2.5 minutes
- 10,000 emails → ~25 minutes
- 50,000 emails → ~2 hours

#### What Gets Synced
- **External Emails**: All emails with contacts outside your organization
- **Automatic Linking**: Emails connect to existing People and Company records
- **Multiple Addresses**: Emails from any address link to the same contact record
- **Updates**: New emails appear immediately

#### What Doesn't Get Synced
- **Internal Emails**: By default, emails between colleagues (same domain) remain private (configured in Settings → Communication)
- **Group Emails**: Distribution lists and group emails are excluded by default (the **Exclude group emails** option in your mailbox settings)
- **Excluded Folders**: Folders you've chosen not to sync (configured under Settings → Apps preferences → Accounts)

#### Internal Emails
Choose if internal emails are synchronized in Loyally:
1. Go to **Settings → Communication**
2. Toggle **Sync Internal Emails** on/off

#### Selective Folder Sync
Control which email folders sync with Loyally:
1. Go to **Settings → Apps preferences**, open the **Accounts** tab and select your connected email account
2. In the **Emails** tab, under **Import**, choose **Some folders**
3. Choose specific folders to include or exclude (Inbox, Sent, Archive, custom folders)

### Troubleshooting Email Sync

#### Common Sync Issues
- **Sync Delays**: Emails appear immediately, but initial imports take longer
- **Missing Emails**: Check if:
  - Folders are excluded in Message Folder settings
  - Contact auto-creation is disabled (emails need existing Loyally records)
  - Email is from colleagues (same domain) or group lists
  - Mailbox is still completing initial sync

#### Email Limitations
- **System Folders**: Some email folders may not be available for sync
- **Aliases**: Only true mailboxes can be connected (not email aliases)

## Calendar

### Before you start

To connect your calendar and configure sync settings, visit Email & Calendar Setup.

### How Calendar Integration Works

Loyally automatically syncs your calendar events and links them to the relevant CRM records, giving you a complete view of your meeting history with contacts and companies.

### Calendar Tab

Next to the Messages tab on records, you'll find a `Calendar` tab that contains the history of meetings scheduled with the record.

#### Available For

- **People**: View all meetings scheduled with a specific contact
- **Companies**: See all meetings related to a company and its employees
- **Opportunities**: Access meeting history related to the company linked to the opportunity

#### Viewing Meeting History

1. **Navigate to a Record**: Go to any Person, Company, or Opportunity record
2. **Select the Calendar Tab**: Click on the `Calendar` tab next to the Messages tab
3. **Browse Meeting History**: View all scheduled meetings and their details
4. **Access Meeting Context**: See meeting participants, times, and related information

### Visibility Settings

Each connected calendar has its own **Event visibility** setting: **Everything** shares the whole event's details with your team, **Metadata** shares only the date and participants.

### What Gets Synced

- **External Meetings**: All meetings with contacts outside your organization
- **Automatic Linking**: Meetings connect to existing People and Company records based on attendee email addresses
- **Meeting Details**: Subject, time, duration, and participants
- **Updates**: New calendar events sync automatically

### What Doesn't Get Synced

- **Internal Meetings**: Meetings with only colleagues (same domain) remain private
- **Private Events**: Events marked as private in your calendar, if you turn on **Exclude private events** in the account's calendar settings

## Email Channels

An email channel connects a shared address, such as `support@yourcompany.com`, to your workspace. Every message it receives is linked to the right people and companies, so your whole team sees the full conversation.

### How email channels work

You set up a channel in up to three stages. Stage 1 gives you a shared inbox. Stages 2 and 3 are optional and only needed if you want to send from the channel's domain.

| Stage                 | What it unlocks                     | What you set up                         | DNS changes |
| --------------------- | ----------------------------------- | --------------------------------------- | ----------- |
| **1. Receive email**  | A shared inbox in Loyally            | A forwarding rule at your mail provider | None        |
| **2. Reply**          | Replies from the shared address     | Five authentication records             | Yes         |
| **3. Send campaigns** | Campaigns from the channel's domain | Two unsubscribe records                 | Yes         |

Stage 3 builds on stage 2. Stage 1 is independent: you can send campaigns from a domain without forwarding its inbox to Loyally.

### Before you begin

Make sure you have:

- The **Workspace** permission on your role in Loyally.
- Access to the forwarding settings at your mail provider, such as Microsoft 365 or Google Workspace, for stage 1.
- Access to your DNS provider, such as Cloudflare or GoDaddy, for stages 2 and 3.

### Stage 1: Receive email

Your mail provider forwards a copy of every incoming message to a private address that Loyally creates for the channel.

**Create the channel**

Go to **Settings → Communication** and click **Add email channel**. Enter
the shared address and the display name people see, then click **Save**.

**Copy the forwarding address**

Loyally shows a **Forwarding address** ending in `@inbound.loyally.example`. Click
**Copy**.

**Turn on forwarding at your mail provider**

Follow the guide for Microsoft
365,
Google
Workspace
or any other
provider.

**Send a test email**

Send a message to the shared address from an outside account. It appears in
Loyally within a couple of minutes.

Your shared inbox is ready. If you only need to read and track conversations, you can stop here.

### Stage 2: Reply from the shared address

Gmail, Outlook and other providers only deliver mail sent on behalf of your domain once you prove you own it. You do that by adding DNS records.

**Open the sending domain**

In **Settings → Communication**, open the channel and scroll to **Sending
domain**.

**Add the authentication records**

At your DNS provider, add the records listed under **Domain
authentication**: three `CNAME` records ending in `._domainkey`, plus an
`MX` and a `TXT` record on `loyally-bounce`. If Loyally also suggests a DMARC
record, add it too.

**Verify**

Click **Check verification**. **Domain authentication** changes to
**Verified** once Loyally finds the records, usually within an hour and at
most 48 hours.

Your team can now reply from the shared address. For provider-specific instructions, see Set up a sending domain.

**Note:** Not planning to send campaigns? Skip stage 3. The **Unsubscribe link** row
  stays **Pending**, which has no effect on replies.

### Stage 3: Send campaigns

Every campaign includes an unsubscribe link. Loyally hosts the unsubscribe page on your own domain, such as `links.yourcompany.com`, so recipients see your brand rather than ours.

**Add the unsubscribe records**

In the same **Sending domain** section, add the two `CNAME` records listed
under **Unsubscribe link**: one on `links` and one on
`_acme-challenge.links`.

**Verify**

Click **Check verification**. **Unsubscribe link** changes to **Verified**,
usually within an hour. It can take a little longer than stage 2 because
Loyally also issues a security certificate for the page.

Loyally only sends a campaign once both **Domain authentication** and **Unsubscribe link** show **Verified**.

### Frequently asked questions

#### Do I need to change DNS to use a shared inbox?

No. Stage 1 only needs a forwarding rule at your mail provider. DNS records
are only needed to send from the channel's domain.

#### Why does the Unsubscribe link stay Pending?

If you have not added the unsubscribe records, that is expected and only
blocks campaigns. If you have added them, check that both `CNAME` records
exist and wait up to an hour. On Cloudflare, set both records to **DNS
only**.

#### Can I send campaigns without forwarding the inbox?

Yes. Campaigns only need stages 2 and 3. Forwarding is what brings incoming
mail into Loyally.

#### Can I use the same domain in two workspaces?

No. A domain can be verified in one workspace only. Loyally tells you if it
is already in use elsewhere.

## Connect Several Mailboxes per User

### Overview

Loyally supports **unlimited email accounts per user**. This is useful if you manage multiple inboxes, such as:
- Personal work email + shared team inbox
- Multiple client-facing email addresses
- Different email accounts for different roles

### How to Add Multiple Mailboxes

1. Go to **Settings → Apps preferences** and open the **Apps** tab
2. Open the app for your provider (**Gmail and Calendar**, **Outlook** or **IMAP**) and click **Add account** (or the **Connect with** button if that provider has no account yet)
3. Connect an additional Google or Microsoft account, or any other mail provider supporting IMAP/SMTP protocols
4. Configure sync settings for this mailbox
5. Repeat for each mailbox you want to connect

### Managing Multiple Accounts

Each connected mailbox has its own settings:
- **Email visibility**: Choose what teammates can see
- **Contact auto-creation**: Enable/disable per mailbox
- **Folder selection**: Choose which folders to sync

### How Emails Appear

Emails from all your connected mailboxes are synced to Loyally and appear on:
- **People records**: Based on the contact's email address
- **Company records**: Based on the email domain
- **Opportunities**: Based on the linked company

**Note:** Each email shows its sender and recipients. When you write an email from Loyally, choose which connected account sends it in the **From** field.

### Important Notes

**Tip:** Aliases already sync through the mailbox they deliver to. To give a shared address or alias its own inbox in Loyally, create an email channel and forward the address to it.

## I Don't See Emails on Records

### Common Reasons

#### 1. Initial Sync Still in Progress
Email sync takes time, especially for large mailboxes. Loyally imports emails at approximately **400 messages per minute** (limited by Gmail API rate limiting).

- **Calendar sync**: Completes in minutes
- **Email sync**: Depends on mailbox size (e.g., 10,000 emails ≈ 25 minutes, 50,000 emails ≈ 2 hours)

**Solution**: Wait for the initial import to complete. You can estimate timing based on your mailbox size.

#### 2. Contact Doesn't Exist in Loyally
Emails only appear on existing People records. If the contact wasn't created yet:
- Enable **Contact Auto-Creation** in your mailbox settings
- Or manually create the Person record first

**Solution**: Go to **Settings → Apps preferences**, open the **Accounts** tab, select your mailbox, and enable contact auto-creation.

#### 3. Internal Emails Are Excluded
Emails between colleagues (same email domain) are not synced by default to maintain privacy.

**Solution**: This is expected behavior. To include them, turn on **Sync Internal Emails** under **Settings → Communication**. This applies to the whole workspace.

#### 4. Email Is from a Group or Distribution List
Group emails and distribution lists are excluded from sync by default.

**Solution**: This is expected behavior. To import them, turn off **Exclude group emails** in your mailbox settings.

#### 5. Folder Not Selected for Sync
If you're using the Message Folder feature, some folders might be excluded.

**Solution**: Go to **Settings → Apps preferences**, open the **Accounts** tab, select your mailbox, and check folder sync settings.

#### 6. Wrong Email Address on Record
The Person record might have a different email address than the one used in the email.

**Solution**: Add the correct email address to the Person record.

### Still Not Working?

1. Try disconnecting and reconnecting your mailbox
2. Contact support if issues persist

## Can I Send Emails from Loyally?

### Current Status

Loyally's email integration is designed to **sync and display** your email history as well as compose and send emails.

When you view an email thread on a record page and click **Reply**, you're able to directly compose and send an email.

### How to send a message from Loyally
Prerequisite: a connected mail account with the ability to send emails, and the **Send Email** permission on your role
1. Open the Command menu with the **Ctrl+K** or **Cmd+K** shortcut
2. Click the "Compose Email" option
3. Choose recipients, add subject, body and attachments to your email
4. Click the "Send" button to send the email

### What You Can Do Today

- **View email history** on People, Companies, and Opportunities records
- **Read full email threads** with contacts in your CRM
- **Track communication context** alongside calendar events
- **Auto-create contacts** from email interactions
- **Reply and compose** emails from Loyally through your connected account

### Sending Emails via Workflows

You **can send emails automatically using workflows**. This is useful for:
- Automated follow-ups
- Notifications to contacts
- Triggered communications based on record changes

Emails sent via workflows go through your connected mailbox account.

### Email Sequences and Newsletters

For email sequences and newsletters, we recommend using workflows to connect Loyally to a dedicated email marketing tool.

**Warning:** Mass emails should not be sent directly from your mailbox to protect your domain reputation. Use a dedicated tool for bulk communications.

## Can I Book Meetings from Loyally?

### Current Status

Yes. Loyally's calendar integration syncs and displays your existing events, and you can also create a new event straight from a record page. The event is created on your connected calendar, not just inside Loyally.

### How to create a meeting from Loyally

Prerequisite: a connected Google, Microsoft or CalDAV account with calendar sync enabled

1. Open a Person, Company or Opportunity record
2. Click the **Create calendar event** action
3. Pick the calendar account to create the event on
4. Add guests, a title, a location and a description
5. Set the start and end (or toggle **All day**) and check the time zone
6. Toggle **Invitations** to email guests, and **Video call** to add a meeting link
7. Click **Create event**

The record you started from is linked to the event automatically, so the meeting shows up on its timeline.

**Note:** The action is hidden if your role doesn't have the "Create Calendar Event" permission, and disabled if the record has no email address to invite.

### Scheduling Meetings via Workflows

You can also create events automatically with workflows:

1. Create a new workflow
2. Select any trigger depending on your needs
3. Add the **Create Calendar Event** node
4. Configure all necessary data
5. Activate the workflow

### What You Can Do

- **Create events** on your connected calendar from a record
- **View meeting history** on People, Companies, and Opportunities records
- **See upcoming meetings** with contacts in your CRM
- **Track meeting context** alongside email communications
- **Auto-create contacts** from meeting participants
