# Data model

## Data Model

### What is a Data Model?

A data model is the structure that defines how information is organized in your CRM. Think of it as the **blueprint** of your customer data — you design it once, then fill it with your actual data.

### Key Concepts

#### Objects

**Objects** are the main categories of data in your CRM. Each object represents a type of thing you want to track.

Loyally comes with standard objects:
- **People** — individuals (contacts, leads, partners)
- **Companies** — organizations
- **Opportunities** — deals or sales
- **Notes** — notes attached to records
- **Tasks** — to-dos linked to records

You can also create **custom objects** for anything specific to your business (e.g., Projects, Subscriptions, Events).

#### Fields

**Fields** are the properties or attributes that describe each object. They store the actual information.

For example, the **People** object has fields like:
- Name
- Email
- Phone
- Job Title
- Company (a relation to the Companies object)

Fields have different **types**: text, number, date, select, multi-select, relation, and more. You can add custom fields to any object.

#### Records

**Records** are the individual entries within an object — the actual data you create and manage.

For example:
- "John Smith" is a **record** in the People object
- "Acme Corp" is a **record** in the Companies object

**An analogy:**
| Data Model Concept | Real-World Analogy |
|-------------------|-------------------|
| **Objects** | Sections in a book (the categories) |
| **Fields** | Columns in a spreadsheet (the properties) |
| **Records** | Rows in a spreadsheet (the actual entries) |

You design the data model (objects + fields) once, then create many records within that structure.

### Why Customize Your Data Model?

Every business works differently. Customizing your data model means you can shape Loyally around **your** processes instead of forcing yours into a rigid system.

Loyally offers full flexibility:
- Create as many custom objects as you need
- Add unlimited custom fields
- The price doesn't change based on customization

### Tips to Design Your Data Model

#### 1. Start with Your Core Objects

Identify the main concepts you work with. Loyally already provides:
- **People** — your contacts
- **Companies** — your accounts
- **Opportunities** — your deals

Think about what else you might need:
- Stripe would need a `Subscriptions` object
- Airbnb would need a `Trips` object
- An accelerator would need a `Batches` object

#### 2. Use Fields for Variations, Not New Objects

If something is just a characteristic of an existing object, make it a **field**.

**Use fields for:**
- Categories and labels (e.g., `Industry` for Companies)
- Status values (e.g., `Stage` for Opportunities)
- Attributes and properties

#### 3. Create an Object When It Stands on Its Own

If the concept has its own lifecycle, properties, or relationships, it deserves an object.

**Create an object for:**
- **Projects** — have deadlines, owners, and tasks
- **Subscriptions** — connect companies, products, and invoices
- **Events** — involve attendees and follow-up actions

These go beyond a single field because they carry their own data and relationships.

#### 4. Create an Object When Records Are Open-Ended

If something can be linked multiple times and you don't know how many, use an object.

**Bad approach:**
Creating fields like `Product 1`, `Product 2`, `Product 3`...

**Good approach:**
Create a `Products` object and relate it to records. This supports one, two, or a hundred products without changing your model.

#### 5. Keep It Simple First

Start with fields. Move to new objects only when you feel the limits:
- Too many fields on one object
- Repeated records that should be separate
- Relationships that don't fit neatly

### Special Note on People, Companies, and Opportunities

**Warning:** **Email and calendar sync only works with People, Companies, and Opportunities.**

These are the only objects where you can access synchronized emails and meetings from your mailbox/calendar. We recommend using them as much as possible.

**Best practices:**
- If you need categories of People, use fields (not new objects)
- Example: Use a `Person Type` field with values "Prospect" and "Partner" instead of creating separate objects
- Create different **views** to filter: one showing partners, another showing prospects

**It's okay to have fields that don't apply to every record.** For example, a `Referral Link` field on People that only applies when `Person Type = Partner`. Hide this field from views where it's not relevant.

### Questions to Guide Your Choice

Ask yourself:

Is this just a property of something I already have, or does it need its own properties?
Will I ever need to track multiple of these per record, without knowing how many?
Does this concept connect to several different objects, not just one?
Will it have its own lifecycle (stages, start/end dates)?

If the answer is "yes" to one or more, it's probably time for a new object.

### Accessing Your Data Model

1. Go to **Settings** in the left sidebar
2. Click **Data Model**
3. View all your objects (standard and custom)
4. Click any object to see and edit its fields

**Note:** **Don't see Data Model in Settings?**

Access to the data model requires the **Data Model** permission on your role. Contact your workspace admin if you need access.

### Need Help?

**Tip:** Want help designing your data model? Find a certified Loyally partner to design and build your objects, fields, and relationships.

## Objects

### Standard Objects

Standard objects are predefined entities in your workspace to help you get started. They're part of a shared data model accessible to all users of Loyally. You can use them as-is, customize them or deactivate them.

#### People

The `People` object stores your contacts. It includes contact details and interaction history, so you can see all your customer interactions in one place.

#### Companies

The `Companies` object stores your business accounts. It includes details like industry, size and location. Companies connect to both `People` and `Opportunities` objects.

#### Opportunities

The `Opportunities` object stores deal-related data. It tracks the progression of potential sales, from prospecting to closure, recording stages, deal sizes, associated account, and expected close date. You can view your sales pipeline in a kanban layout.

#### Notes

The `Notes` object stores free-form notes that can be attached to People, Companies, Opportunities, and other records. Use notes to capture meeting summaries, important details, or any contextual information.

#### Tasks

The `Tasks` object stores to-dos and action items. Tasks can be linked to People, Companies, Opportunities, and other records. Track due dates, assignees, and completion status to stay on top of your follow-ups.

### Custom Objects

Custom objects let you store information that's unique to your organization and that standard objects can't handle. For example, if you're SpaceX, you may want to create a custom object for Rockets and Launches.

#### Creating a New Custom Object

To create a new custom object:

1. Go to Settings in the sidebar on the left.
2. Under Workspace, go to Data Model. Here you'll be able to see an overview of all your existing Standard and Custom objects (both active and deactivated).

3. Click on `+ Add object` at the top. Enter the name (both singular and plural), choose an icon, and add a description for your custom object and hit Save (at the top right). Using Listing as an example of custom object, the singular would be "listing" and the plural would be "listings" along with a description like "Listings that hosts created to showcase their property."
4. Your custom object is now created and will appear in your sidebar. You can start adding records to it right away.

### Managing Objects

#### Deactivating Objects
If you don't need a standard or custom object:
1. Go to Settings → Data Model
2. Find the object you want to deactivate and click it
3. Go to object's **Settings** tab
4. Click `Deactivate` button
5. The object will be hidden from your workspace but data is preserved

#### Reactivating Objects
To bring back a deactivated object:
1. Go to Settings → Data Model
2. Enable `Deactivated` filter
3. Look for deactivated objects (they have `Deactivated` next to their name)
4. Click `⋮` and then `Activate` to reactivate it
5. The object and all its data will be restored

### Best Practices

#### When to Create Custom Objects
- **Unique business entities**: Things specific to your industry or process
- **Complex relationships**: When you need to track connections between multiple entities
- **Scalable data**: When you might have many instances of something

#### When to Use Fields Instead
- **Simple attributes**: Properties that describe existing objects
- **Categories or labels**: Ways to classify existing records
- **Single values**: Information that doesn't need its own lifecycle

#### Object Naming
- **Use clear, descriptive names**: Make it obvious what the object represents
- **Follow conventions**: Use singular for the object name, plural for the collection
- **Consider your team**: Choose names everyone will understand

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

## Relation Fields

### Types of Relations

#### One-to-Many
One record in Object A can be linked to many records in Object B.

**Example:** One Company can have many People (employees).

#### Many-to-One
Many records in Object A can be linked to one record in Object B.

**Example:** Many People can belong to one Company.

#### Relations to Multiple Object Types

Some objects can link to multiple object types on one side of the relation.

**Example:** A Note can be attached to one Person AND one Company AND one Opportunity simultaneously. The Note is on the "many" side, connecting to multiple "one" sides.

Similarly, a Project (on the "one" side) could receive links from multiple People, multiple Companies, and multiple Notes.

**Warning:** **Import/Export limitation**: Relations pointing to multiple object types are not yet supported for CSV import. This is on our roadmap.

#### Many-to-Many

Many records in Object A can be linked to many records in Object B.

**Example:** Many People can be linked to many Projects, and vice versa.

Many-to-many relations use a **junction object** pattern: an intermediate object that connects both sides. With the junction relation feature, Loyally displays the final linked records directly, hiding the intermediate object from the UI.

**Note:** The **This is a relation to a Junction Object** toggle appears on a one-to-many relation field with a single target object, when that target looks like a junction object (its own relations, ignoring system ones, are all many-to-one) and has another relation to point through.

See How to Create Many-to-Many Relations for a complete step-by-step guide.

### Creating a Relation Field

1. Go to **Settings → Data Model**
2. Select the object where you want to add the relation
3. Click **+ New field**
4. Under **Name and type**, set **Type** to **Relation**
5. Configure the **Relation** section, which reads as a sentence:
   - **Each [object]**: **Has many** (one-to-many) or **Belongs to one** (many-to-one)
   - **Of**: the target object(s) to relate to
   - **Name on [your object]**: the name of the relation field on the object you're editing
   - **Name on [target object]**: the name of the relation field that will appear on the target object
6. Click **Save**

### Standard Relations

Loyally comes with pre-built relations between standard objects:

| From Object | To Object | Relation Type |
|-------------|-----------|---------------|
| People | Companies | Many-to-One |
| Opportunities | Companies | Many-to-One |
| Opportunities | People  | Many-to-One |

### Best Practices

#### Planning Relations
- **Map your data model**: Plan relations before creating them
- **Consider direction**: Think about which object "owns" the relationship
- **Avoid circular dependencies**: Keep your data model clean

#### Naming Relations
- **Use clear names**: Make it obvious what the relation represents
- **Be consistent**: Use similar naming patterns across relations
- **Consider both sides**: Name both sides of the relation appropriately

#### Performance
- **Don't over-relate**: Too many relations can slow down your workspace

### Limitations
- **Deleting relations** removes the link but not the related records
- **Circular relations** should be avoided for data integrity

## Validation Rules

### What Are Validation Rules?

A validation rule is a condition that must be true before a record can be created or updated. If the condition is false, Loyally blocks the save and shows a message explaining what needs to change.

Use rules to require information at the right time, such as an amount before an opportunity becomes a customer, or to prevent inconsistent values, such as an end date before a start date.

**Note:** Validation rules are available on the Organization plan or above. You need permission
  to edit the data model to manage them.

### Create a Validation Rule

1. Go to **Settings → Data Model** and select the object you want to configure.
2. Open the **Settings** tab, find **Validation rules**, and click **Add rule**.
3. Give the rule a name and, optionally, a description to explain its purpose.
4. Write a **Condition**. Start typing a field name or function and select suggestions from the helper panel.
5. Under **Error**, enter a **Message** that tells people how to fix the record. Use **Show on** to attach it to a specific field or select **Whole record**.
6. Check the **Preview** to see how the condition behaves on existing records.
7. Click **Activate** to start enforcing the rule.

New rules stay inactive until you activate them. A rule needs a name, a valid condition, and an error message before it can be activated.

#### Preview Your Rule

The preview uses up to three recent records from the selected object. Use the arrows to move between them and inspect the values used by the condition.

| Status      | Meaning                                                                                  |
| ----------- | ---------------------------------------------------------------------------------------- |
| **Valid**   | The record meets the condition.                                                          |
| **Blocked** | The record fails the condition. The preview also shows your error message.               |
| **Error**   | The condition could not be evaluated. Check the error details and adjust the expression. |

Previewing a rule does not change any records. If the object has no records yet, create a few to try the preview.

### Write a Condition

Write the condition that allows a save. For example, `employees > 0` allows a company to be saved only when its employee count is greater than zero.

Use field names such as `employees`, rather than display labels such as **Employees**. Selecting a field from the helper inserts the correct reference.

| Syntax                           | Use                                 |
| -------------------------------- | ----------------------------------- |
| `==`, `!=`, `<`, `<=`, `>`, `>=` | Compare values.                     |
| `and`, `or`, `not`               | Combine or negate conditions.       |
| `+`, `-`, `*`, `/`               | Calculate values.                   |
| `stage in ['NEW', 'CUSTOMER']`   | Check whether a value is in a list. |
| `true`, `false`                  | Compare boolean fields.             |
| `now`                            | Use the date and time of the save.  |

Put text in single or double quotes and use parentheses to group conditions. Use `and` and `or` rather than `&&` and `||`: `||` joins two values as one text, skipping a value that is not set, as `concat` does.

#### Check for Missing Values

| Function                      | Use                                                                                                  |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- |
| `isEmpty(value)`              | Check for a missing value, empty text, an empty list, or an empty composite field.                   |
| `isDefined(value)`            | Check whether a value is set. Empty text still counts as defined.                                    |
| `isNonEmptyString(value)`     | Check that a value is text with at least one character.                                              |
| `includes(listOrText, value)` | Check whether a list contains a value or text contains a substring. Text matching is case-sensitive. |
| `arrayLength(list)`           | Get the number of items in a list.                                                                   |

To make a field required, use `not isEmpty(fieldName)`. This also works for composite fields such as emails and addresses.

#### Compare Dates

| Function                                               | Use                                                                                                                                                                                                                                    |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dateDiff(from, to, unit)` | Get the number of whole units from one date to another. Minutes and hours are elapsed time; days, weeks, months, quarters and years count calendar days and months, in UTC. Negative when `to` is earlier. |
| `dateAdd(date, amount, unit)` | Move a date by a whole number of units, in UTC. A month added to the 31st lands on the last day of the month. |
| `dateTrunc(date, unit)` | Get the start of the unit that contains the date, in UTC. Weeks start on Monday. |
| `datePart(date, part)` | Get one part of the date as a number, in UTC: `"YEAR"`, `"QUARTER"`, `"MONTH"`, `"WEEK"`, `"DAY"`, `"DAY_OF_WEEK"` (1 is Monday), `"HOUR"` or `"MINUTE"`. |
| `isInRelativeDateRange(date, direction, amount, unit)` | Check whether a date falls in a period counted from today, in UTC. `direction` is `"PAST"`, `"NEXT"` or `"THIS"`, `unit` is `"DAY"`, `"WEEK"`, `"MONTH"`, `"QUARTER"` or `"YEAR"`. `"PAST"` and `"NEXT"` leave out the current period. |

#### Compute Values

| Function                                    | Use                                                                       |
| ------------------------------------------- | ------------------------------------------------------------------------- |
| `if(condition, valueIfTrue, valueIfFalse)` | Get the second value when the condition is true, otherwise the third one. |
| `coalesce(value, ...fallbacks)`             | Get the first value that is set.                                          |
| `concat(value, ...values)`                  | Join values as one text. Values that are not set are skipped.             |
| `lower(text)`, `upper(text)`                | Change the letter case of a text.                                         |
| `min(number, ...numbers)`, `max(number, ...numbers)` | Get the smallest or largest number. Values that are not numbers are ignored. |
| `roundTo(number, decimals)`                 | Round a number to a number of decimals.                                   |

`daysSince(date)` has been removed. Use `dateDiff(date, now, 'DAY')` instead.

Date comparisons use the UTC calendar day when a date has no time. Two date-times compare as instants, so equivalent offsets and fractional-second spellings compare equally. This also changes existing expressions that compared those values as text.

Units are `"MINUTE"`, `"HOUR"`, `"DAY"`, `"WEEK"`, `"MONTH"`, `"QUARTER"` or `"YEAR"`. For example, `dateDiff(closeDate, now, "DAY") >= 0 and dateDiff(closeDate, now, "DAY") <= 30` allows a save only on the close date or in the 30 days after it.

#### Reference Composite and Related Fields

Use a dot to read part of a composite field, such as `name.firstName` or `amount.amountMicros`. You can also read a field through a many-to-one relation, such as `company.name` on a person. Select fields from the helper to find the available paths.

Currency amounts are stored in micros: one currency unit equals `1000000` micros. For example, `amount.amountMicros >= 100000000` requires an amount of at least 100 in the record's currency.

For select fields, compare the stored option value, such as `'CUSTOMER'`, rather than its display label. Check the helper examples for the values available on your field.

### Example Rules

Adapt the field names and option values to your data model. The `startDate`, `endDate`, and `tags` fields below are examples of custom fields.

| Goal                                                           | Condition                                                              | Suggested error message                                                       |
| -------------------------------------------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Require a company name                                         | `not isEmpty(name)`                                                    | Enter a company name.                                                         |
| Require a positive amount when an opportunity reaches Customer | `stage != 'CUSTOMER' or amount.amountMicros > 0`                       | Enter an amount greater than zero before moving this opportunity to Customer. |
| Require a person to be linked to a company                     | `isDefined(company)`                                                   | Select a company for this person.                                             |
| Require an end date to be on or after the start date           | `isDefined(startDate) and isDefined(endDate) and endDate >= startDate` | Enter a start date and an end date on or after it.                            |
| Require at least one tag                                       | `arrayLength(tags) > 0`                                                | Add at least one tag.                                                         |

The opportunity example uses `or` to make the amount requirement conditional: other stages can be saved without an amount.

### When Rules Are Checked

Active rules are checked when records are created or updated, including changes made through the API, imports, and workflows. A record must pass all active rules for its object to be saved.

Activating a rule does not change existing records. A record that fails the new condition must be corrected the next time it is saved.

A condition that reads a related record is evaluated when the record the rule belongs to is saved. Editing the related record alone does not recheck it.

### Edit, Disable, or Delete a Rule

Return to **Settings → Data Model → your object → Settings → Validation rules**, then click the rule.

- **Edit:** Update the condition or message, check the preview, and click **Save**. For an inactive rule, this button is **Activate**.
- **Disable:** In **Danger zone**, click **Disable** to stop enforcing the rule while keeping its configuration. Click **Enable** to enforce it again.
- **Delete:** In **Danger zone**, click **Delete** and confirm to permanently remove the rule. Existing records are not changed.

Deactivating or deleting a field used in a condition also deactivates the rules that read it. Review those rules before enabling them again.

To define validation rules in an app, see the developer guide.

## Create Custom Objects

### Overview

Custom objects let you store information unique to your business that standard objects don't cover. For example: Projects, Products, Tickets, or Listings.

**Note:** **Not sure if you need an object or a field?** See Understanding Your Data Model for guidance.

### Steps

1. Go to **Settings → Data Model**
2. Click **+ Add object**
3. Fill in:
   - **Singular name** (e.g., "Listing")
   - **Plural name** (e.g., "Listings")
   - **Icon**
   - **Description** (optional)
4. Click **Save**

Your object appears in the sidebar immediately.

### Next: Add Fields

New objects start with basic fields. Add custom fields to capture the data you need:

1. In **Settings → Data Model**, select your object
2. Click **+ New Field**
3. Choose a field type, configure, and save

See How to Create Custom Fields for details on field types and configuration.

### Connecting to Other Objects

To link your object to People, Companies, or other objects, create a relation field. See How to Create Relation Fields.

### Deactivating an Object

If you no longer need an object:
1. Go to **Settings → Data Model → object of your choice → Settings**
2. Click the **Deactivate** button

The object is hidden but data is preserved. You can reactivate or permanently delete later.

## Create Custom Fields

### Steps

1. Go to **Settings → Data Model**
2. Select the object you want to add a field to
3. Click **+ New Field**
4. Under **Name and type**, enter the field name and pick a **Type** (see Fields for all types). The type defaults to Text
5. Configure field-specific settings under **Customization** (see below), when the type has any
6. Click **Save**

**Quick method:** Click the **+** at the end of column headers in any table view → **Customize fields**.

### Show the Field in Views

New fields aren't automatically visible. To display:
1. Open the object's table view
2. Click **Options → Fields**
3. Open **Hidden Fields** and click the **eye icon** next to your field to show it
4. Drag to reorder

### Configuration Options

#### For Select / Multi-Select

1. Click **+ Add option** to create choices
2. Set a **default option** if desired
3. Drag to reorder options

**Note:** **Use API names for imports.** To see each option's API name, open the **⋮** menu next to **Options** and choose **Show API values**. See Field Mapping.

#### For Currency Fields

Set the **default currency** (USD, EUR, etc.) for new records.

#### For Phone Fields

Set the **default country code** to pre-fill for new phone numbers.

#### Making a Field Unique

Toggle **Unique** to prevent duplicate values across records.

**Note:** If duplicates exist (including in deleted records), you'll get an error. Clean up duplicates first.

#### Setting Default Values

For Select fields, you can choose which option is pre-selected for new records. For True/False fields, set whether it's true or false by default.

### Deactivating a Field

1. Go to **Settings → Data Model** and select the object
2. Click the field to open it
3. In **Danger zone**, click **Deactivate**

Data is preserved. You can reactivate or permanently delete later.
