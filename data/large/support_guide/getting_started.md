# Getting started

## Create a Workspace

### Step 1: Registration
1. Navigate to Loyally Sign Up.
2. Select your preferred sign-up method:
    - **Continue with Google** for Google account registration.
    - **Continue with Microsoft** for Microsoft account registration.
    - Or, **Continue with Email** for email registration.

### Step 2: Workspace & Profile Setup
Loyally creates your workspace, then asks you to connect your Google or Microsoft account (you can skip this), create your user profile, and invite your team.

### Step 3: Choosing a Trial Period

Choose between two trial periods:

#### 30 days
With credit card

#### 7 days
Without credit card

Both trials include:
-  Full access
-  Unlimited contacts
-  Email integration
-  Custom objects
-  API & Webhooks

You can change plan or billing interval later under **Settings → Billing**. Remember that you can cancel your subscription anytime.

### Support
For queries or help, connect with the dedicated support team at contact@loyally.example or send a message on Discord.

## Configure Your Workspace

### Before you start

**Note:** **Quick Win**: Start with connecting your mailbox. This gives you immediate value and helps your team see Loyally in action with real data. You can do so under Settings → Apps preferences.

### 1. Customize your data model
Loyally offers the flexibility you need to shape the data model that will best support your day-to-day.
Create objects and fields of any type, including relations between your different objects. You can do so under Settings → Data model.
Here are a few tips:
- **You are not limited in the number of custom fields or custom objects**. Adding custom objects and fields will not lead to upgrading your plan.
- **People, Companies and Opportunities are the three objects from where you can access the emails and meetings synchronized from your mailbox and calendar**. We recommend using those as much as possible, adding fields to categorize your records if need be. Here is an example:
    - It is best to use the People object for your prospects and partners, creating a field on the People object named ```Person Type```, instead of creating a Partner custom object, because you would not be able to access the emails exchanged with this person from the Partner records.
    - Create different views under People, one to display partners and one to display prospects.
- Two People cannot have the same email address. Two Companies cannot have the same domain.
- You can deactivate standard fields and objects you do not want to use.
- You can hide fields from views: don't be afraid of creating fields, you won't have to display all of them.

Read this article to learn how to design your data model.

### 2. Bring your data in
Bringing your existing data into Loyally gives your team context from the start.

#### Connect your mailbox
If you have not done so when creating your workspace, connect your **Google or Microsoft account** under Settings → Apps preferences. This allows Loyally to:
- Import your messages and meetings
- Auto-create contacts based on interactions (optional)
- Keep communication history visible for your team

**Using another provider?**
You can add another mailbox via IMAP/SMTP or another calendar via CalDAV. Go to **Settings → Apps preferences** to configure.

#### Import data via CSV
Use the Command menu (```Cmd + K``` or ```Ctrl + K```) to import People, Companies, Opportunities, or any custom objects via CSV.

**Key guidelines**:
- Download the sample file to understand the expected format
- Limit each file to 10k records
- Remove duplicate emails for People or duplicate domains for Companies
- Review and fix errors (highlighted in yellow) before importing

Read this article to learn more about data import.

### 3. Create your first view
Creating different views is key to making the data actionable for your team.
Here is how to proceed:
-  **Add or hide columns**
    Manage the fields visible in a given view by clicking on Options → Fields (from the top right). You can show/hide fields from there.

- **Reorder fields**
    Reorder the fields from a given view by clicking on Options → Fields (from the top right). Drag and drop the fields to reorder them.

- **Filter your view**
    Narrow down the records displayed using the Filters from the top right.

- **Sort records**
    Reorder records displayed using the Sort function from the top right, or by clicking directly on the column name.

-  **Choose the layout**
    You can switch to a **Kanban layout** or a list **Group By** layout, as long as the object has a `Stage` or similar select-type field.

- **Save your view as Favorites**
    This can be done using the dropdown menu showing the different views.

### What's next?
Start creating automations using workflows.

## Navigate Around Loyally

### The Main Layout
The center of the screen is **where your records live**: People, Companies, Opportunities, Tasks, Notes, Dashboards, Workflows and any other object you created. This is where the day-to-day work happens.
You can **view, edit, or delete records** from there, as well as **create new views**.

### The Sidebar
On the left side, from the top to the bottom, you'll be able to:
- Switch between your **several workspaces** using the dropdown menu or create a new workspace
- Use the **search bar** (press `/` to focus on it instantly)
- Open the **Settings** section
- Have direct access to your **Favorite views**. Favorites are unique for each user.
- Switch between different objects
- **Create automations** using workflows

Use the collapse button at the top of the sidebar, or choose **Collapse sidebar** from the command menu. When collapsed, use **Expand sidebar** to show it again.

### The Command Menu

The command menu gives you **quick access to actions** in Loyally. You can access it in two ways:
- **Keyboard shortcut**: Press `Cmd + K` (Mac) or `Ctrl + K` (Windows)
- **Mouse**: Click the three dots in the top right corner
From there, you can:
- Create new records
- **Import and export data via CSV**
- Create new views
- Access deleted records (Loyally supports soft and hard deletes)
- Open a settings page by typing its name
- See the keyboard shortcuts to quickly access objects in your workspace

### The Search Bar
The search bar is accessible via the Command Menu, at the top of your sidebar, or by pressing `/` to focus on it instantly. Search works across all objects.

### The Side Panel
When you click on a record, the side panel appears on the right. This gives you a quick overview of the record's key information, without bringing you to another page. From there, you can decide to close this overview or to get additional information about this record, by clicking on the Open button.

### Views
Every object (like Opportunities or People) supports multiple views. You're not limited in the number of views per object.

Use the dropdown menu at the top left of the main layout to switch between the different views. For example:
- Use a Kanban view to track opportunities by stage
- Use Group By view to create sections and improve efficiency
- Use filters to focus on specific records (e.g. leads created last week)
- Save filtered views to reuse them later
- Favorite views for fast access

If you're new to Views, read our Views & Pipelines guide to learn how to create and customize them.

### Settings
Open your Settings from the top left to:
- **Connect your mailbox and calendar** accounts for seamless email and calendar sync
- Customize your **data model**: create custom objects, fields, and relationships
- **Access the API playground and configure webhooks**
- **Manage user permissions** and workspace access controls
- Invite team members and manage user roles
- Edit your profile and workspace preferences
- Configure billing and monitor workflow credits usage
- **Access Support** to reach out via live chat
- **Open the Documentation** to browse the User Guide and developer docs

**Note:** If you do not see all those sections under Settings, reach out to your workspace administrator — some sections have restricted access.

## Glossary

### API
API (Application Programming Interface) allows you to connect Loyally with other software systems and build custom integrations.

### Apps
Apps are custom extensions built as code that can define data models and logic functions. They enable developers to create reusable customizations that can be deployed across multiple workspaces.

### Code Actions
Code Actions are workflow steps that let you write custom JavaScript to transform data, make calculations, or perform complex logic that isn't possible with built-in actions.

### Command Menu
The Command Menu is a quick-access interface (opened with `Cmd + K` on Mac and `Ctrl + K` on Windows) that lets you perform actions, create records, and navigate your workspace efficiently.

### Company & People
The CRM has two fundamental types of records:
- A `Company` represents a business or organization.
- `People` represent your company's current and prospective customers or clients.

### Custom Fields
Custom Fields are data fields you create to capture information specific to your business needs and processes.

### Data Model
A Data Model is the structure that defines how information is organized in your CRM, including what objects exist, their properties (fields), and how they relate to each other.

### Favorites
Favorites are records you've marked for quick access, appearing in your sidebar for instant navigation to important data.

### Field
A field refers to a specific area where particular data is stored for an entity.

### Iterator
An Iterator is a workflow action that loops through an array of items, executing subsequent actions for each item in the list.

### Kanban
A `Kanban` is a visual way to track your business processes using cards and columns. Each column represents a stage in your process (for example: new, ongoing, won, lost), and you move records through these stages as they progress.

### Object
An Object is a data structure that represents a specific type of entity in your CRM (like People, Companies, or Opportunities). Objects can be standard (built-in) or custom (created by you).

### Opportunities
Opportunities in Loyally CRM are potential deals or sales with accounts or contacts.

### Record
A Record is an instance of an object, like a specific account or contact.

### Relation Fields
Relation Fields create connections between different objects, allowing you to link records together (like connecting a Person to a Company).

### Standard Fields
Standard Fields are pre-built data fields that come with objects by default and provide common functionality across all workspaces.

### Tasks
Tasks in Loyally CRM are assigned activities relating to contacts, accounts, or opportunities.

### Triggers
Triggers are the starting point of a workflow — the event or condition that initiates the automation. Examples include record creation, record updates, webhooks, or scheduled times.

### Views
You can customize the display of your records using views, setting different filters, layouts and sorting options for each view.

### Upsert
Upsert is an operation that combines "update" and "insert" — it updates an existing record if a match is found, or creates a new record if no match exists.

### Webhooks
Webhooks are automated messages sent from Loyally to other applications when specific events occur, enabling real-time data synchronization.

### Workflows
Workflows are automated processes that trigger actions based on specific conditions, helping you automate repetitive tasks and business processes.

### Workspace
A `Workspace` typically represents a company using Loyally. It holds all the records and data that you and your team members add to Loyally.
It has a single domain name, which is typically the domain name your company uses for employee email addresses.

### Workspace Members
Workspace Members are the Loyally users from your team who have access to your workspace. They can be assigned as owners or assignees for records.
