# Loyally CRM: frequently asked questions

## Data Model FAQ

### Object Management

#### Can I delete a custom object?

Yes, custom objects can be deleted. You can also deactivate them first, which hides the object and its data from the interface while preserving the data.

#### Can I delete standard objects (People, Companies, etc.)?

No, standard objects cannot be deleted. You can only deactivate them, which hides them from the interface but preserves the data.

#### How many custom objects can I create?

You can create as many custom objects and fields as you need — the price doesn't change.

#### Can I rename a standard object?

You can rename the label of standard objects (People, Companies, Opportunities), but not their API names. The API names are fixed for consistency across all Loyally workspaces.

#### Can I change an object's icon?

Yes, you can change the icon for both standard and custom objects in **Settings → Data Model**.

#### Can I reorder objects in the sidebar?

Yes. With the **Layouts** permission, enter sidebar customization mode to drag and drop items. This order is shared across the workspace. Items in **Favorites** are personal to each user and can be reordered without entering customization mode.

#### Can I hide objects from the sidebar?

You can hide objects you don't use from the sidebar without deleting them. You can show them again from **Settings → Data Model**.

### Field Capabilities

#### Can I change a field type after creation?

No, field types cannot be changed after creation. If you need a different type, create a new field with the correct type, migrate your data, then deactivate the old field.

#### Why do I need different singular and plural names?

Our GraphQL API uses both forms for different operations:
- `createPerson` (singular) for single record actions
- `createPeople` (plural) for bulk operations

This creates limitations when singular and plural forms are the same, but it improves the developer experience.

#### Why are some field names protected?

Certain field names like `type` or `workflow` are reserved for system use. Choose alternative names like `Category` or `Classification` instead.

#### What happens when I deactivate a field?

- The field is hidden from the interface
- Existing data is preserved
- You can still access the field via API
- Existing relations remain but you can't create new ones
- You can reactivate the field later

#### Can I make a field required?

There is no required toggle on fields. On the Organization plan or above, add a validation rule such as `not isEmpty(fieldName)` to block saves when a field is empty.

#### What's the difference between unique and required?

- **Unique**: No two records can have the same value in this field
- **Required**: The field must have a value (set with a validation rule)

#### Can I create formula fields?

Yes. Open the settings of a custom Text, Number, True/False, Date, Date and Time, Select, Rating or Currency field and write an expression in its **Formula** section. The field computes its value from other fields on the record and its related records. See Formula Fields for the syntax and examples.

For logic a formula can't express, you can still use workflows to calculate and update field values.

#### Can I have nested fields in my objects?

To show a value from a related record, use **Summary columns**. Summary columns add table columns that show a field of a related record, or count, total or list related records. A formula field can also read fields of related records.

To store the value on the record itself, create a custom field and use a workflow to synchronize it. For example, to keep a company's industry on a Person record, create a custom field on People and copy the value with a workflow.

#### Can I reorder fields in objects?

Yes, go to Settings → Data model → object of your choice → Layout and click **Customize** in the **Customize record page** card. If this button is disabled, you must create a record, or you need the **Layouts** permission.

### Relations

#### Can I have a relation pointing to the same object?

Yes! Self-referencing relations are supported and recommended for use cases like account hierarchies. For example, create a relation from Companies to Companies to track parent/child accounts.

#### Can I create many-to-many relationships?

Yes, with a junction object: an intermediate object with two one-to-many relationships. Loyally can then show the linked records directly.

For example, to link People and Projects (many-to-many), create a "Project Assignments" object with:
- A relation to People (many assignments → one person)
- A relation to Projects (many assignments → one project)

#### What are relations to multiple object types (Morph relationships)?

These allow one object to relate to multiple different object types through a single field. For example, Notes can be attached to People AND Companies AND Opportunities simultaneously.

Each Note links to one Person, one Company, and one Opportunity at the same time.

#### Can I have multiple relations between the same objects?

Yes, you can create multiple relations between the same two objects. For example, a Company could have both a "Primary Contact" and "Billing Contact" relation to People.

#### What happens to relations when I delete a record?

When you delete a record, the relation link is removed from the related records. The related records themselves are not deleted.

#### Can I create circular relations?

While technically possible, circular relations (A → B → C → A) should be avoided as they can cause confusion and potential performance issues.

### Access and Permissions

#### Where can I see and edit my data model?

Go to **Settings → Data Model** to view and edit all your objects and fields.

#### Why can't I see the Data Model under Settings?

It requires the **Data Model** permission on your role. Reach out to your workspace administrator.

### Data Management

#### Is there a limit to how many records I can have?

There's no hard limit on record counts. However, very large datasets may impact performance in some views. Use filters and views to manage large datasets effectively.

#### Can I import data into custom objects?

Yes, you can import CSV data into any object, including custom objects. The import process supports field mapping for custom fields.

#### Can I export my data model configuration?

Currently, there's no built-in export for data model configuration. Contact support if you need to migrate your data model between workspaces.

#### How many fields can a single object have?

The maximum number of fields a single object can have is 1600 fields as per Postgres limits, including both existing and deleted fields. Be aware that Loyally won't fix your workspace if the limit of 1600 fields is reached as it falls under our Fair Usage policy.

### Need More Help?

Check our Implementation Services for help with complex data model design.

## Billing FAQ

### Pricing

#### Can I use Loyally for free while self-hosting?

Yes, you can use Loyally for free while self-hosting. You get the CRM features of the Pro (Cloud) plan plus custom roles, with AI running on your own AI provider keys instead of personal AI usage and workspace credits. Support from our core team is not included. Support is accessible via our Discord community.

If you want to self-host and need the Premium features (SSO, row-level permissions and more), you can choose the paid Organization (Self-Hosted) license. This also includes support from the Loyally team and removes the requirement to publish custom code as open-source before distributing.

#### What are the Premium features?

Premium features are available on the Organization and Enterprise plans on Cloud and on Organization (Self-Hosted), for example custom roles, row-level permissions and validation rules. On Cloud, SSO, audit logs and index management are included in the Enterprise plan and in Organization (Early), and Pro (Early) includes index management too. See the full list in Pricing Plans.

#### Are the Cloud and Self-Hosted Organization plans the same?

Not exactly. Organization (Self-Hosted) also includes SSO and audit logs, which on Cloud are part of the Enterprise plan. Organization (Cloud) includes personal AI usage and workspace credits. However, a cloud subscription cannot be used for self-hosted deployments. Self-hosted requires an Organization key.

#### What is personal AI usage?

On the Pro, Organization and Enterprise plans, each member gets a weekly AI allowance for AI chat and web search: about 100 AI tasks per week on Pro, about 200 on Organization and about 500 on Enterprise. It is used before workspace credits and renews every Monday.

#### Do you offer free seats for view-only users?

We do not offer free seats. Pricing is per user and each user needs a license to access Loyally.

#### Where can I switch my subscription to another plan?

You can do so under `Settings → Billing → Plans`. Then click on `Upgrade to` on a higher plan, or `Switch to` on a lower one. A switch to a lower plan takes effect at the end of your current billing period.

#### Where can I switch my subscription to yearly?

You can do so under `Settings → Billing`. Then click on `Switch to annual`.

#### Where can I switch my subscription to monthly?

You can do so under `Settings → Billing`. Then click on `Downgrade to monthly`.

#### Where can I see my credit usage?

You will find this under `Settings → Billing`. Click `View usage` for the detailed breakdown.

#### How many workflow credits do we have?

Workflows use your workspace credits, and the number depends on your plan and your number of users:
- **Pro**: 1 credit per user per month
- **Organization**: 2 credits per user per month
- **Enterprise**: 4 credits per user per month
- **Organization (Early)** with personal AI usage: 4 credits per user per month
- **Other Early plans**: 5 credits per month, or 50 per year on yearly billing

#### How does workflow credit consumption work?

Each workflow action consumes credits based on its complexity:
- **Basic internal operations** (such as search, update, or create records) consume very few credits
- **More complex operations** like code nodes and requests to external services consume more credits
- **AI prompts** also consume more credits based on usage
- **Apps** also consume more credits similarly to code nodes

Credits are deducted in real-time when workflows or apps execute. You can monitor your usage in **Settings → Billing** to track consumption and remaining credits.

#### Can I buy more workflow credits?

You can buy additional credits under `Settings → Billing`.

#### Can I buy more workflow credits only for 1 month?

Yes, go to `Settings → Billing`, click `Manage` in the `Credits` section, choose how many credits you want, and confirm. They'll be applied for the current billing period. Then click `Manage` again, change the value back to the original, and confirm — the downgrade will be applied starting the next billing period.

### Billing

#### Where can I manage the Billing details?

You can do so under `Settings → Billing`.

#### Where can I update my payment method?

You can do so under `Settings → Billing`. Then click on `View billing details`. You'll be able to add a new payment method there.

#### Where can I update my billing information?

You can do so under `Settings → Billing`. Then click on `View billing details`. You'll be able to edit the billing information there.

#### Where can I access my invoices?

You can do so under `Settings → Billing`. Then click on `View billing details`. You'll see all your invoices at the bottom of the screen.

#### Why are my seats different from the number of users in my workspace?

Workspace seat counts are synchronized with the payment system every 6 hours; invoices are adjusted based on the difference.

#### Why did I get an invoice for a new workspace member?

When a new workspace member is added to the workspace, an invoice is sent to cover the difference. When a workspace member is removed, the change is applied in the next standard monthly/yearly invoice.

## Settings FAQ

### Workspace Settings

#### How do I change my workspace name?

1. Go to **Settings → General**
2. Find the **Name** field
3. Enter your new name
4. Changes save automatically

#### How do I update my workspace logo?

1. Go to **Settings → General**
2. Click on the current logo or upload area
3. Select an image file (PNG, JPEG, or GIF under 10MB)
4. The logo updates immediately

#### Can I have multiple workspaces?

Yes, you can create and be a member of multiple workspaces. Each workspace has its own data, settings, and subscription.

#### How do I delete my workspace?

1. Go to **Settings → General**
2. Scroll to **Danger zone**
3. Click **Delete workspace**
4. Type your email to confirm the deletion

Note: This permanently deletes all data and cannot be undone.

#### I accidentally created multiple workspaces. What should I do?

Delete the workspaces you no longer need under **Settings → General → Delete workspace**.

**Warning:** Do not delete your **account** (accessible under Settings → Profile): your account is shared among all your workspaces. Deleting your account removes access to ALL workspaces.

#### How do I disable my workspace without deleting it?

If you want to temporarily disable your workspace (not permanently delete it), go to **Settings → Billing** and click **Cancel Plan**. Your data will be preserved for a grace period.

### Profile Settings

#### How do I change my password?

1. Go to **Settings → Profile**
2. In the **Change Password** section, click **Change Password**
3. Open the email you receive and follow the link to set your new password

#### How do I enable two-factor authentication?

1. Go to **Settings → Profile**
2. In the **Two Factor Authentication** section, click **Authenticator App**
3. Scan the QR code with your authenticator app
4. Enter the verification code

#### I lost my authenticator app. How do I sign in?

Ask a workspace admin with the **Security** permission to generate a recovery code from your member page. On the verification screen, click **Lost your authenticator? Use a recovery code** and enter it. The code works once and expires after 1 hour.

#### Can I change my email address?

Yes, in **Settings → Profile**, click **Edit** next to your email. If you turned on two-factor authentication, enter your verification code to confirm the change. You can't change it while you belong to two or more workspaces; in that case, reach out to contact@loyally.example.

#### How do I delete my account?

1. Go to **Settings → Profile**
2. Scroll to **Danger zone**
3. Click **Delete account**
4. Confirm by typing your email

Note: This removes your access to all workspaces.

### Experience Settings

#### How do I switch between light and dark mode?

1. Go to **Settings → Experience**
2. Find the **Appearance** section
3. Select **Light**, **Dark**, or **System settings**

#### How do I change the date format?

1. Go to **Settings → Experience**
2. Find Date Format
3. Select your preferred format
4. Changes apply immediately

#### How do I change my time zone?

1. Go to **Settings → Experience**
2. Find Time Zone
3. Select your local time zone
4. All timestamps will adjust

#### Can I change the language?

1. Go to **Settings → Experience**
2. Find **Language** in the **Interface** section
3. Select from available languages
4. The interface updates to your selection

### Account Settings

#### How do I connect my email account?

1. Go to **Settings → Apps preferences** and open the **Accounts** tab
2. Click **Connect with Google**, **Connect with Microsoft** or **Connect via IMAP/SMTP**. If you already have an account connected, open the provider in the **Apps** tab instead and click its **Connect** button, or **Add account** if that provider already has an account
3. Authorize access
4. Configure sync settings

#### Can I connect multiple email accounts?

Yes, you can connect multiple email accounts. Go to **Settings → Apps preferences → Accounts** and add additional accounts as needed.

#### Do emails between colleagues show up on records?

Not by default. Emails where everyone shares your company's domain aren't synced unless **Sync Internal Emails** is on, under **Settings → Communication**.

#### How do I disconnect an email account?

1. Go to **Settings → Apps preferences → Accounts**
2. Find the account to remove and open its menu
3. Click **Disconnect account** and confirm. Syncing stops and credentials are removed, but synced emails and events are kept and come back if you reconnect

To also remove the synced emails and events, choose **Delete account and synced data** instead. This deletes them permanently and cannot be undone.

#### What happens to a member's records when I remove them?

Their records, including deals, are deleted from the workspace along with their account, so reassign any deals first.

### Domains

#### Can I customize my workspace domain?

Yes, on instances with multiple workspaces enabled, such as Loyally Cloud. Go to **Settings → General**, find the **Workspace domain** section, and click **Subdomain** or **Custom Domain**:

- **Subdomain**: Use a Loyally subdomain like `yourcompany.loyally.example`
- **Custom domain**: Use your own domain like `crm.yourcompany.com` (requires DNS configuration and, on Loyally Cloud, the Organization plan or above)

A subdomain is quick to set up, while a custom domain provides a fully branded experience for your team.

#### How do approved access domains work?

You can configure approved access domains so team members with company email addresses can automatically join your workspace. Go to **Settings → Members → Invite**, click **Add Approved Access Domain**, add your company domain (e.g., `yourcompany.com`), and verify it through the email link.

### Early Access Features

#### What are Early Access features?

Early Access features are capabilities being tested before general release.

#### Are Early Access features safe to use?

Early Access features are functional and safe to use, but may change based on user feedback before general availability.

#### How do I enable Early Access features?

1. Go to **Settings → Community**
2. Scroll down to the **Features** section
3. Find the feature you want
4. Toggle it on
5. The feature becomes available immediately

## Records FAQ

Most actions on records live in the **command menu**. Open it with `Cmd + K` (Mac) or `Ctrl + K` (Windows), or click the **⋮** icon on the top right of the page. It only lists the actions you can take on what is selected, with your role's permissions.

### Create and Edit

#### How do I create a record?

1. Open the object from the sidebar, for example **Companies**
2. Click **Create** at the top right of the page

You can also open the command menu and choose **Create** followed by the object name. In a Kanban view, hover a column header and click **+**, or click **+ New** at the bottom of the column, to create a record in that stage.

#### How do I edit a record?

Click a cell in the table to edit that field in place. Click the record's name to open it, by default in the side panel. To go to the full record page and edit every field there, click the expand icon at the top of the side panel, or press `Cmd + Enter` (Mac) or `Ctrl + Enter` (Windows).

#### How do I link a record to another record, like a person to a company?

Click the relation field, for example **Company** on a person, and pick the record to link. If the field is not shown in your view, open the record and edit it from the record page.

#### How do I add a company's logo?

By default, Loyally shows a company's logo automatically from its **Domain Name** field. Fill in the company's website domain and the logo appears.

To use a different image, an admin can choose another field as the **Record image** in the object's settings, under **Settings → Data Model**. The Record image can be a Files, Links or Avatar field. On a self-hosted instance where `ALLOW_REQUESTS_TO_LOYALLY_ICONS` is set to `false`, no logo is shown from the domain.

### Select Several Records

#### How do I select several records?

In a table view, tick the checkbox at the start of each row. To select every record in the view, tick the checkbox in the table header.

Once records are selected, right-click one of them or open the command menu to see the actions you can take on the selection.

#### How do I update several records at once?

1. Select two or more records with their checkboxes
2. Right-click the selection, or open the command menu, and choose **Update** followed by the object name
3. Set the fields you want to change on every selected record

#### Can I update records by importing a spreadsheet?

Yes, if each row has a unique identifier, such as an email address. In multi-select fields, such as tags, the imported options replace the ones already on the record.

#### How do I merge duplicate records?

1. Select 2 to 9 duplicate records one by one with their row checkboxes. The table header checkbox selects the whole view, which hides **Merge**
2. Open the command menu and choose **Merge** followed by the object name

From a record page, you can also choose **Merge with Another** followed by the object name. Merging needs the permissions to update and to destroy records of that object.

### Delete and Restore

#### How do I delete a record?

1. Tick the checkbox at the start of the record's row
2. Right-click the row, or open the command menu
3. Choose **Delete** followed by the object name

From a record page, open the command menu and choose **Delete** followed by the object name. You need the permission to delete records of that object.

#### How do I delete several records at once?

1. Tick the checkbox of each record, or the checkbox in the table header to select every record in the view
2. Right-click the selection, or open the command menu
3. Choose **Delete** followed by the object name

To delete a specific set of records, filter the view first, then select all.

#### How do I find and restore deleted records?

Deleted records are kept for 14 days by default before they are permanently removed. An admin with the **Security** permission can change this period in **Settings → General → Security**, under **Erasure of soft-deleted records**.

1. Open the object, for example **Companies**
2. Open the command menu and choose **See deleted** followed by the object name
3. Select the records to bring back
4. Choose **Restore** and confirm

Choose **Hide deleted** followed by the object name to go back to the normal view.

#### How do I permanently delete records?

Only deleted records can be permanently deleted.

1. Open the deleted records with **See deleted** in the command menu
2. Select the records
3. Choose **Permanently destroy** followed by the object name, and confirm

This cannot be undone. It needs the permission to destroy records of that object.

### Notes, Tasks and Emails

#### How do I add a note or a task to a record?

1. Open the record, for example a company or an opportunity
2. Go to its **Notes** or **Tasks** tab
3. Hover the widget and click **+** in its header, or click **New note** or **New task** when the record has none yet

The note or task is linked to that record.

#### How do I send an email to a person from Loyally?

Select the person and choose **Send Email**, or open the command menu and choose **Compose Email**. You need a connected mailbox that can send, and the **Send Email** permission on your role.

### Search, Export and Favorites

#### How do I search for a record?

Press `/` anywhere to search across all objects. You can also click the search box at the top of the sidebar, which opens the command menu, and type the record's name.

#### How do I export records?

Open the command menu on an object's page and choose **Export View** to download the records of the current view as a CSV file. To export only some records, select them first and choose **Export**. Exporting needs the **Export CSV** permission on your role.

#### How do I add a record to my favorites?

Select the record, or open it, then choose **Add to Favorites** from the command menu. Favorites appear in the sidebar and are personal to you.

#### How do I find a past AI chat?

Open the command menu and choose **Open chat**, then pick the conversation from the list. This needs the **Ask AI** permission on your role.
