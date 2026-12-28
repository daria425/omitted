# Settings

## Settings

### Initial Setup

When you first create your workspace, there are several key settings to configure.

#### Workspace Name and Logo
1. Go to **Settings → General**
2. Update your workspace name
3. Upload your company logo
4. Changes save automatically

#### Time Zone and Date Format
1. Go to **Settings → Experience**
2. Select your time zone
3. Choose your preferred date format
4. Changes save automatically

### Essential Configurations

#### Connect Email and Calendar
Set up email and calendar sync:
1. Go to **Settings → Apps preferences** and open the **Accounts** tab
2. Click **Connect with Google** or **Connect with Microsoft**. If you already have an account connected, open the provider in the **Apps** tab instead and click its **Connect with** button, or **Add account** if that provider already has an account
3. Authorize access
4. Configure sync settings

#### Invite Your Team
Add team members to your workspace:
1. Go to **Settings → Members** and open the **Invite** tab
2. Under **Invite by email**, enter email addresses (comma-separated)
3. Optionally pick a role (otherwise the default role applies)
4. Click **Invite**

**Note:** Before inviting your team, check the **Default Role** under **Settings → General → Security** (in the **Other** section). New members are automatically assigned this role when they join.

### Workspace Settings Checklist

- Workspace name and logo configured
- Time zone and date format set
- Email and calendar connected
- Team members invited
- Roles and permissions configured

## Workspace Settings

### Workspace Picture
- **Upload Logo**: Add a custom workspace logo
- **Supported formats**: PNG, JPEG, and GIF files under 10MB
- **Remove**: Delete the current workspace logo

### Workspace Name
- **Name**: Change your workspace display name
- This name appears to all workspace members

### Interface
Set defaults for how the workspace looks to everyone in it:
- **Accent color**: The color of main actions, focus, and selection. Defaults to blue.
- **Scale**: The interface size (**Smaller**, **Normal**, **Large** or **Larger**) for members who haven't picked their own. Defaults to **Normal**.

### Danger Zone
**Warning:** Deleting your workspace permanently removes all data and immediately revokes access for all members — this action cannot be undone.

To delete your workspace:
1. Click the **Delete workspace** button
2. Type your email to confirm, then click **Delete workspace**

**Note**: Only members whose role has the **Workspace** settings permission can delete workspaces.

## Profile Settings

### Personal Information

#### Name and Email
- **Display Name**: Update how your name appears to other workspace members
- **Email Address**: Change your login email (requires verification). You can't change it if you belong to two or more workspaces. If you turned on two-factor authentication, Loyally asks for your verification code before it changes your email
- **Profile Picture**: Upload a custom avatar or use your initials

### Security Settings

#### Two-Factor Authentication (2FA)
Enable 2FA to add an extra layer of security to your account:
1. Go to **Settings → Profile**
2. In the **Two Factor Authentication** section, click **Authenticator App**
3. Scan the QR code with your authenticator app
4. Enter the verification code to confirm

#### Lost Your Authenticator
If you can't access your authenticator app, ask a workspace admin for a recovery code. The code works once and expires after 1 hour by default. Then:
1. Sign in with your email and password
2. On the verification screen, click **Lost your authenticator? Use a recovery code**
3. Enter the recovery code and click **Continue**

Your current authenticator for that workspace is removed and your other sessions are signed out. Set up two-factor authentication again from **Settings → Profile**.

#### Password Management
- **Change Password**: Click **Change Password** (or **Set Password**) to receive an email with a link to update it
- **Password Requirements**: Must be 8 to 50 characters long

### Profile Management

#### Delete Account
**Warning:** Deleting your account will permanently remove your access to all workspaces. This action cannot be undone. You'll lose access to all workspaces where you're a member. If you only want to exit specific teams, consider leaving individual workspaces instead.

To delete your account:
1. Go to **Settings → Profile**
2. Scroll to **Danger zone**
3. Click **Delete account**
4. Confirm by typing your email address

## Experience Settings

### Appearance

Choose your visual theme:
- **Light**: Clean, bright interface
- **Dark**: Easier on the eyes in low-light conditions
- **System settings**: Automatically matches your device's theme

### Language

Select your preferred language for the Loyally interface from the **Language** dropdown in the **Interface** section.

### Scale

Adjust the size of the interface from the **Scale** dropdown in the **Interface** section. Choose **Smaller**, **Large** or **Larger**, or keep **Workspace default** to follow the workspace scale set under **Settings → General**.

### Formats

Configure date, time, number, time zone, and calendar start day.

| Setting | Description |
|---------|-------------|
| **Time zone** | Your local time zone for accurate timestamps and scheduling |
| **Date format** | How dates appear (e.g., Dec 12, 2025) |
| **Time format** | 12-hour (7:22 PM) or 24-hour format |
| **Number format** | Decimal and thousands separators (e.g., 1,234.56) |
| **Calendar start day** | First day of the week (Sunday, Monday or Saturday) |

Each setting can be set to **System settings** to automatically match your device preferences, or you can choose a specific format.

### How to Update

1. Go to **Settings → Experience**
2. Adjust your preferences in each section
3. Changes save automatically

## Domain Settings

### Workspace Domain

Configure under **Settings → General**, in the **Workspace domain** section. This section only appears on instances with multiple workspaces enabled, such as Loyally Cloud.

Edit your subdomain name or set a custom domain for your workspace. On Loyally Cloud, a custom workspace domain requires the **Organization** plan.

#### Customize Domain
1. Click **Subdomain** to edit your subdomain (e.g., `yourcompany.loyally.example`)
2. Or click **Custom Domain** to set up a custom domain (e.g., `crm.yourcompany.com`)

For custom domains, you'll need to configure DNS settings with your domain provider.

### Approved Domains

Configure under **Settings → Members → Invite**.

Add your company domain to let team members sign up for this workspace automatically.

#### Add Approved Access Domain
1. Click **Add Approved Access Domain**
2. Enter your company domain (e.g., `yourcompany.com`)
3. Under **Email verification**, enter an email address at that domain
4. Save, then open the verification link sent to that address. The domain shows as **Pending** until it is verified

Once verified, anyone with an email address at that domain can join your workspace without needing a direct invitation.

**Note:** This is useful for allowing your entire team to self-register while keeping the workspace restricted to your organization.

### App Custom Domains

Configure under **Settings → Apps → your app → General → App URL**. The **App URL** section appears when the app has HTTP-triggered functions.

Apps that expose routes on the web are served from a dedicated URL, shown in the **App URL** section. You can serve an app from a domain you own instead.

#### Add Custom Domain
1. Click **Add Custom Domain**
2. Enter the domain you want to use (e.g., `app.yourcompany.com`)
3. Configure DNS settings as instructed
4. Verify the domain

Only that app's routes are reachable on the domain. SSL certificates are provisioned automatically.

## Community Settings

### About Community Settings

The Community section allows you to enable Early Access features before they're generally available as well as search for Loyally partners.

### Early Access Features

Early Access features are capabilities that are still being tested before general availability.

**Currently in Early Access:**
* **Inbox**: share AI chat threads with teammates and triage them from a shared inbox.
* **MCP servers**: connect remote MCP servers so AI chat, agents and workflows can use their tools.
* **New REST Metadata API Format**: `/rest/metadata/objects` and `/rest/metadata/fields` return objects and fields directly, without the legacy `data.objects` / `data.fields` wrapper. Workspaces created since May 2026 already use it. The legacy format is being discontinued; turn this on to test your integrations.

#### How to Enable Early Access Features
1. Go to **Settings → Community**
2. Navigate to the **Features** section
3. Find the feature you want to enable
4. Toggle it on
5. The feature will be available immediately

**Note:** Early Access features may change based on user feedback. Your input helps us improve Loyally!

### Feature Feedback

Your feedback helps improve Loyally:
- Report issues with Early Access features
- Share how you're using new features
- Suggest improvements via the community Discord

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
