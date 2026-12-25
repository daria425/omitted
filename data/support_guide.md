# Loyally CRM: support guide

## Fields

### About Fields

Fields are like columns in a spreadsheet. They store different types of data like text, numbers, or dates. Fields can be standard (built-in) or custom (the ones you create).

#### Standard Fields

Standard fields come built-in with Loyally to handle common business needs.

For example, `First Name` and `Last Name` are standard fields in the `People` object. They store text data for individual names.

You cannot delete standard fields, but you can deactivate them if you don't need them.

You can also customize the options of the standard `SELECT` type fields, for example the options for the `Stage` on Opportunities.

#### Custom Fields

Custom fields can be added to any object. You can store text, numbers, dates, dropdown selections, and more. Use custom fields to track information that's specific to your business.

For instance, a custom field for SpaceX could be `Rocket Active Status`, indicating if a rocket is operational.

### Field Types

Loyally supports various field types:

| Type | Description | Example |
|------|-------------|---------|
| Address | Structured address with street, city, state, country, postal code | Office Address |
| Array | List of text values | Nicknames |
| Avatar | One icon, emoji or image used as the record's picture, with optional icon and background colors | Project icon, Team badge |
| True/False | True/false checkbox | Is Active |
| Currency | Monetary value with currency code | Deal Amount (USD) |
| Date | Date values | Close Date |
| Date and Time | Date with time | Meeting Time |
| Emails | Email addresses (with primary + additional) | Contact Email |
| Files | Files attached to the record | Contracts |
| Full Name | First name and last name | Contact Name |
| JSON | Structured JSON data | Custom metadata |
| Links | URLs with labels (primary + secondary) | Website, LinkedIn |
| Multi-select | Multiple choices from a predefined list | Tags, Categories |
| Number | Numeric values (integers or decimals) | Quantity, Score |
| Phones | Phone numbers with country code (primary + additional) | Work Phone |
| Rating | Star rating (1-5) | Priority, Score |
| Relation | Links to records in other objects | Company → People |
| Rich Text | Formatted multi-line text | Description, Notes |
| Select | Single choice from a predefined list | Stage, Status |
| Text | Single line of text | Name, Title |

### Formula Fields

Custom Text, Number, True/False, Date, Date and Time, Select, Rating, and Currency fields can compute their value from other fields and related records instead of being filled in by hand.

### Create a Custom Field

To add a custom field to any object, follow these steps:
1. Go to `Settings` in the left sidebar.
2. Go to `Data Model`, then select the object you wish to customize.
3. Proceed by clicking on `+ New Field`.
4. Choose a field name and type that suits your requirements. Consider adding a field description for better understanding.

Your newly created field is now available within the application's fields. To display it on a specific view, click on the options menu, then select `Fields`.

**Quick way:** Click the **+** button at the top right of any object table, then select `Customize fields`. This takes you directly to the Data Model settings.

### Deactivate a Field

You can deactivate a field to hide it from the app without losing your data. Think of it as hiding the field rather than deleting it.

Here's how you can do it:

1. Find the field you want to deactivate in your object settings.
2. Click the field to open it.
3. In the **Danger zone** section, click `Deactivate`.

What happens when you deactivate a field?

1. **In the app:** The field disappears and you can't add new values to it.
2. **Existing relationships:** If it's a relation field, existing connections stay, but you can't create new ones.
3. **API access:** You can still access the field and its data through the API.

You can reactivate Standard and Custom Fields. Custom fields can also be permanently deleted.

### Make Fields Unique

Make a field unique to ensure distinct records cannot have the same value. For example, email addresses are unique for each person.

If you get an error when setting uniqueness, check for duplicate values in your data (including deleted records).

### Indexes (Advanced)

Database indexes are managed automatically — adding your own is rarely necessary and easy to get wrong. For the cases where you know you need one, open `Settings → Data Model → <object>`, go to the **Settings** tab and click **Manage indexes** in the **Advanced** section.

### Field Configuration Best Practices

#### Naming Conventions and Limitations
- **Singular and plural names must be distinct**: Our GraphQL API needs distinct names for mutations
- **Protected field names**: some names are reserved for system usage (e.g., `type`, `workflow`)

#### Currency and Phone Fields
- **Default currency**: can be configured via the data model
- **Default country codes**: can be configured for phone fields via the data model

#### Phone and Email Categories
- **Tag each phone number or email address** with a category, such as Mobile or Work. Turn on **Categories** in the Phones or Emails field's settings
- **Default options**: Mobile, Work and Home for phones; Work and Personal for emails. You can rename, reorder, remove or add options, each with its own icon
- **Where categories appear**: a category picker sits to the left of each number or address when you edit it, and the category icon shows next to each value
- **Filtering**: the Advanced filter offers **Primary Phone Category** and **Email Categories** for fields with categories
- **Workflows**: steps that set field values, such as Create Record and Update Record, show a **Category** select under Phones and Emails values

#### Select Fields
- **A default option can be selected** for each Select field

#### Record Text Fields
- **Each object has one main display field**: This field appears in the leftmost column and represents the record when linked to other objects. It must be a Text or Full Name field. For example, People uses `Name` as the main field, so when you link a person to a company, you'll see their name in the company's view.

## Pricing Plans

### Overview

Loyally offers flexible pricing to fit teams of all sizes, whether you prefer cloud hosting or self-hosting. See current prices on loyally.example/pricing.

### Cloud Plans

#### Pro (Cloud)
For one team:
- All core CRM features
- Email and calendar sync
- Workflows and automations
- **Admin** and **Member** roles
- Personal AI usage: about 100 AI tasks per member per week
- 1 workspace credit per user per month
- LinkedIn messaging: $7 per account per month
- Email and chat support
- API calls: 50 per minute

**Note:** Premium features (custom roles, row-level permissions, SSO and more) are not included in the Pro plan.

#### Organization (Cloud)
For teams that need to control access and keep data accurate:
- Everything in Pro
- Personal AI usage: about 200 AI tasks per member per week
- 2 workspace credits per user per month
- Call Recorder: 10 free hours per user per month, shared by the workspace
- LinkedIn messaging: 1 free account per member
- **Premium features**: custom roles, row-level permissions, validation rules, usage limits and a custom domain
- Email and chat support
- API calls: 100 per minute

#### Enterprise (Cloud)
For companies that need more control and priority support:
- Everything in Organization
- Personal AI usage: about 500 AI tasks per member per week
- 4 workspace credits per user per month
- Call Recorder: 20 free hours per user per month, shared by the workspace
- SSO (SAML/OIDC), audit logs with custom log retention of up to 3 years, and index management
- Priority support

See Credits for how personal AI usage and workspace credits work.

#### Early Cloud Plans
Subscriptions that started before the current plans keep their price and terms for as long as they stay on them. The Plans page tags these plans **Early**. Once you switch away from one, you can't pick it again.
- **Organization (Early)** with personal AI usage (the previous Organization plan): about 500 AI tasks per member per week, 4 workspace credits per user per month, 20 free Call Recorder hours per user per month, the Premium features, SSO, audit logs, index management and priority support. LinkedIn messaging costs $7 per account per month.
- **Pro (Early)** and **Organization (Early)** without personal AI usage: 5 workspace credits per month (50 per year on yearly billing). Both include index management. Pro (Early) keeps custom roles with field-level permissions. Organization (Early) adds the Premium features, SSO, audit logs and priority support.

### Self-Hosted Plans

#### Free (Self-Hosted)
Host Loyally on your own infrastructure at no cost:
- All Pro CRM features, plus custom roles
- AI runs on your own AI provider keys, without personal AI usage or workspace credits
- Community support via Discord
- Full control over your data

#### Organization (Self-Hosted)
For teams who need premium features while self-hosting:
- Everything in Free
- **Premium features**: row-level permissions, SSO and more
- Loyally team support
- No requirement to publish custom code as open-source before distributing

### Premium Features

Premium features are available on the Organization and Enterprise plans on Cloud, and on the Organization (Self-Hosted) plan:
- **Custom roles**: Roles beyond Admin and Member, with object and field permissions (on Cloud, Pro (Early) keeps them too; self-hosted instances include them on every plan)
- **Row-level permissions**: Fine-grained access control at the record level
- **Validation rules**: Block saves that break a rule you define
- **Usage limits for members, API keys and apps**: Cap what each of them can spend
- **Custom domain**: Serve your workspace from your own domain (also available on self-hosted instances)
- **Unlimited workspaces**: Create as many workspaces as you want (self-hosted only)
- **Private source code**: No requirement to publish changes to a publicly available repository (self-hosted only)

On Cloud, these features are included in the Enterprise plan and in Organization (Early), but not in the current Pro and Organization plans:
- **SSO integration**: Single Sign-On with your identity provider (also on Organization (Self-Hosted))
- **Audit logs**: Check what each workspace member has been doing (also on Organization (Self-Hosted))
- **Index management**: Create custom indexes to speed up queries (also on Pro (Early); self-hosted instances include it on every plan)

### Switching Plans

#### Switch to Another Plan
1. Go to **Settings → Billing → Plans**
2. Click **Upgrade to** a higher plan, or **Switch to** a lower one
3. Review the summary and confirm

An upgrade applies immediately, with a prorated charge for the rest of your current billing period. A switch to a lower plan applies at the end of your current billing period. During a trial, the switch applies immediately and your trial continues.

Before you confirm, the summary lists the features the new plan doesn't include. When the new plan keeps logs for a shorter time, older logs are deleted.

#### Switch to Yearly Billing
1. Go to **Settings → Billing**
2. Click **Switch to annual**
3. Save with annual billing

#### Switch to Monthly Billing
1. Go to **Settings → Billing**
2. Click **Downgrade to monthly**
3. Save with monthly billing

### Get an Organization Key

The Organization (Self-Hosted) plan runs on your own infrastructure. To get started, install Loyally with Docker Compose, then follow the steps below to activate your Organization license.

If you already have a self-hosted Loyally instance, you can get your Organization key directly from its settings:

1. Go to **Settings → Admin Panel → Organization**

2. Click **Get Organization Key**
3. When you are redirected to Stripe, enter your payment details and confirm
4. When your Organization key is displayed, paste it into the Organization settings page and activate the Organization license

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

## Update Existing Records via Import

### Overview

Need to update many records at once? Instead of editing them one by one, use the CSV import to bulk update existing records.

**Use cases:**
- Update job titles for multiple people
- Change company information in bulk
- Add data to new custom fields
- Correct data errors across many records

### How It Works

When you import a file containing a **unique identifier** that matches an existing record, Loyally updates that record instead of creating a duplicate.

| If unique identifier... | Loyally will... |
|-------------------------|----------------|
| Matches an existing record | **Update** the existing record |
| Doesn't match any record | **Create** a new record |
| Is missing from your file | **Create** a new record (with auto-generated ID) |

**Warning:** **Multi-Select fields are overwritten, not merged.**

If a record has `Option A` and `Option B` selected, and you import `["Option C"]`, the record will only have `Option C` after import. The import replaces all previous selections—it does not add to them.

To keep existing values, include them all in your import: `["Option A","Option B","Option C"]`

### Step 1: Export Your Current Data

First, export the records you want to update:

1. Navigate to the object (People, Companies, etc.)
2. **Add the columns you need** — click **Options → Fields** to show the fields you want to update
3. **Filter if needed** — narrow down to only the records you want to update
4. Click **⋮** → **Export View**
5. Save the CSV file

**Note:** **Why export first?** The exported file has the correct format, includes unique identifiers, and maps automatically during import.

#### What Gets Exported

- All visible columns in your current view
- The record's unique identifiers (`id`, `email`, `domain`)
- Current field values you can modify

### Step 2: Edit the CSV File

Open the exported file in your spreadsheet application (Excel, Google Sheets, etc.):

1. **Keep the unique identifier column** — don't delete `id`, `email`, or `domain`
2. **Update the values** in the columns you want to change
3. **Remove columns you don't need to update** (optional, but cleaner)
4. **Don't change unique identifier values** — or Loyally will create new records

#### Example: Updating Job Titles

**Exported file:**
```csv
id,email,firstName,lastName,jobTitle
550e8400-e29b-41d4-a716-446655440001,john@acme.com,John,Smith,Sales Rep
550e8400-e29b-41d4-a716-446655440002,jane@acme.com,Jane,Doe,Sales Rep
550e8400-e29b-41d4-a716-446655440003,bob@acme.com,Bob,Johnson,Sales Rep
```

**After your edits:**
```csv
id,email,firstName,lastName,jobTitle
550e8400-e29b-41d4-a716-446655440001,john@acme.com,John,Smith,Account Executive
550e8400-e29b-41d4-a716-446655440002,jane@acme.com,Jane,Doe,Senior Account Executive
550e8400-e29b-41d4-a716-446655440003,bob@acme.com,Bob,Johnson,Account Executive
```

**Warning:** **Don't change the unique identifier values.**

If you change `john@acme.com` to `john.smith@acme.com`, Loyally will create a new record instead of updating the existing one.

### Step 3: Import the Updated File

1. Navigate to the object
2. Click **⋮** → **Import [Object]** (for example, **Import People**)
3. Upload your edited CSV file
4. **Ensure the unique identifier is mapped** — verify `email`, `domain`, or `id` is mapped correctly
5. Review the field mappings
6. Check for errors
7. Click **Confirm**

Loyally matches records by the unique identifier and updates them with new values.

### Choosing the Right Unique Identifier

| Object | Recommended | Alternative | Notes |
|--------|-------------|-------------|-------|
| **People** | `email` | `id` | Email is human-readable |
| **Companies** | `domain` | `id` | Domain is human-readable |
| **Custom objects** | Any unique field | `id` | Use your custom unique field |

**Note:** **Use only ONE unique identifier.** Don't map both `email` AND `id`. This can cause confusion and errors.

#### Using Custom Unique Fields

If you have a custom field marked as unique (like an external ID from another system):
1. Include that field in your export and import
2. Map it during import
3. Loyally will match on that field

### Step 4: Verify the Updates

After importing:
1. Open a few updated records
2. Verify the changes were applied
3. Check that no duplicate records were created

### What About Fields Not in Your File?

**Fields not included in your import file remain unchanged.**

| Your file includes... | Result |
|-----------------------|--------|
| `email`, `jobTitle` | Only `jobTitle` is updated; other fields stay the same |
| `email`, `jobTitle`, `phone` | `jobTitle` and `phone` are updated |

This means you only need to include the fields you want to change (plus the unique identifier).

### Combining Updates and New Records

You can update existing records AND create new ones in the same import:

```csv
email,firstName,lastName,jobTitle
john@acme.com,John,Smith,Senior Manager    ← Updates existing (email matches)
newperson@acme.com,New,Person,Analyst      ← Creates new (email doesn't match)
```

### Common Mistakes to Avoid

| Mistake | Problem | Result | Solution |
|---------|---------|--------|----------|
| **Changing unique identifier** | Changed `john@acme.com` to `john.smith@acme.com` | Creates new record instead of updating | Keep unique identifiers unchanged |
| **Multiple unique fields** | Mapping both `email` AND `id` | Potential matching conflicts | Map only ONE unique identifier |
| **No unique identifier** | File only has `firstName`, `lastName`, `jobTitle` | All rows create new records | Always include `email`, `domain`, or `id` |
| **Case mismatch** | File has `John@acme.com` but Loyally has `john@acme.com` | Creates new record | Export from Loyally to get exact values |

### FAQ

#### What if some records don't exist yet?

Records with unique identifiers that don't match existing records will be created as new records. This lets you update and create in the same import.

#### Can I clear/empty a field value?

No. An empty cell is skipped, so the existing record keeps its current value. To clear a value, edit the record in Loyally.

#### What happens to fields I don't include in the import?

Fields not in your import file remain unchanged on existing records. Only fields you include are updated.

#### Can I update relation fields (like Company)?

Yes! Include the relation's unique identifier (e.g., `companyDomain`) and map it to the relation field. The relation will be updated.

#### How do I know which records will be updated vs. created?

During the import review step, Loyally shows you how many records will be updated vs. created based on unique identifier matches.

#### Can I undo a bulk update?

There's no automatic undo. We recommend exporting your data as a backup before making bulk updates.

### Best Practices

1. **Export first** — always start from an export to ensure correct format
2. **Backup before updating** — export your data before making bulk changes
3. **Test with a few records** — try updating 5-10 records first before doing a large batch
4. **Use human-readable identifiers** — `email` and `domain` are easier to verify than `id`
5. **Only include necessary columns** — fewer columns means less chance for errors

## Member Management

### Invite New Members

#### Using Email Invitation
1. Go to **Settings → Members → Invite**
2. Under **Invite by email**, enter one or more email addresses, separated by commas
3. Optionally select a role for the new members (otherwise they get the default role)
4. Click **Invite**

The invited person will receive an email with a link to join your workspace.

#### Using Invite Link
The **Invite by link** section only appears when **Invite by Link** is turned on under **Settings → General → Security**.

1. Go to **Settings → Members → Invite**
2. Copy the workspace invite link
3. Share the link with new team members
4. They'll receive access once they sign up

### View and Manage Members

#### View All Members
Go to **Settings → Members → Team** to see all active members

Go to **Settings → Members → Invite** to see pending invitations

#### Edit a Member's Profile
Click on a member to open their profile page. As an admin, you can:
- Edit their **name**
- Update their **profile picture**
- **Impersonate** their account (useful for troubleshooting)
- **Delete** their account

#### Change a Member's Role
On the member's profile page:
1. Open the **Permissions** tab
2. View the currently assigned role
3. Select a different role from the dropdown
4. Click **Update role** to confirm. The change takes effect immediately

#### Remove a Member
1. Click on the member to open their profile
2. Click **Delete account**, then **Remove member** to confirm

**Warning:** Removed members lose access immediately. Their records stay in the workspace, but they are unassigned from them.

**Note:** The removed member's synced email and calendar accounts stop syncing. They and the member's private views and workflows are reassigned to you if you have the Admin role, otherwise to the admin who joined the workspace first. If no admin is left to take them over, the member can't be removed.

#### Reset a Member's Two-Factor Authentication
If a member lost access to their authenticator app, an admin can give them a one-time recovery code.

You need the **Security** permission and two-factor authentication set up on your own account.

1. Click on the member to open their profile
2. In the **Two-factor authentication** section, click **Generate recovery code**
3. Enter the code from your own authenticator app to confirm
4. Copy the code and share it with the member through a channel you trust

The code works once and expires after 1 hour by default. It is only shown once. Generating a new code replaces the previous one, and you can click **Revoke** to cancel a pending code. The member gets an email when a code is issued.

When the member uses the code, their authenticator for this workspace is removed and they are signed out of their other sessions. If the workspace enforces two-factor authentication, they are asked to set up a new authenticator right away. If they leave before finishing, generate a new code for them: until that setup is done, the member can only set up an authenticator through a recovery code.

**Note:** You can't generate a recovery code for yourself. Only a server administrator can generate one for another server administrator.

### Pending Invitations

Pending invitations are listed under **Invite by email** in **Settings → Members → Invite**, with their role and expiry:
- **Resend invitation** (reload icon): Send the invitation email again
- **Remove invitation** (trash icon): Revoke the invitation before it's accepted

### Approved Access Domains

Allow team members to join automatically based on their email domain:

1. Go to **Settings → Members → Invite**
2. Under **Approved Domains**, click **Add Approved Access Domain** and enter your company domain (e.g., `yourcompany.com`)
3. Verify the domain from the email link. Once verified, anyone with that email domain can join without an invitation
