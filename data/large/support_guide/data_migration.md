# Data migration

## Data Migration

### Import Methods

Loyally supports two main methods for importing data:

| Method | Best For | Volume Limit |
|--------|----------|--------------|
| **CSV Import** | Standard migrations, regular updates | 10,000 records per file |
| **API Import** | Large-scale migrations, automation | Unlimited |

**Note:** For very large datasets (hundreds of thousands of records), use the API. Our implementation partners can help run these scripts if needed.

### CSV Import Basics

You can import data for any object using CSV, XLSX, or XLS files. Each file should contain **only one type of object** (e.g., only People records).

**Note:** **Fields must exist before import.** Uploading a CSV creates records but does not create fields. If you need custom fields, create them first under **Settings → Data Model**.

#### Steps
1. Navigate to the object where you want to import data
2. Click the **⋮** icon on the top right (this is the Command Menu) and click on **Import [Object]** (for example, **Import People**)
3. Click **Download sample** to get a file in the expected format
4. Upload your formatted CSV file
5. Map your columns to Loyally fields
6. Review errors (highlighted in yellow) and fix them, directly editing in the UI
7. Confirm the import

#### Importing Relations Between Objects
You can import relations between objects using the CSV import function. You need to reference the related object using a unique field from this object: the `id`, the primary email for People, the user email for Workspace Members, the domain name for Companies, any other field set as unique in the data model for any other object.

**Note:** **Deleted records count toward uniqueness.** Soft-deleted records (visible under Command Menu → See deleted [Object]) are included in uniqueness checks. If you import a record with the same unique value as a deleted record, the deleted record will be restored.

**Warning:** **Import Order Matters!**

When importing related objects, upload files in this order:
1. **Companies** first (the "one" side of relationships)
2. **People** second (linked to Companies via companyId)
3. **Opportunities** third (linked to Companies/People)
4. **Custom objects** with relations last

Why? The "one" side of a one-to-many relationship must exist before you can reference it. For example, the Company record must exist before you import a Person with that company's ID.

Please refer to this article for a step-by-step guide on how to proceed.

### Export Data

Export your workspace data for backups, reporting, or migration.

#### Steps
1. Navigate to the object you want to export
2. Configure the view with the columns you need
3. Click **⋮** → **Export View**
4. Save the CSV file

**Note:** **Only visible columns are exported.** The CSV file will only contain the columns displayed in your current view. Add or hide columns before exporting to control what data is included.

**Note:** **Export limits**: An export stops if the file exceeds 1 GB or takes more than one hour to generate.

### Permissions

Data import and export require specific permissions:
- **Import**: Requires "Import CSV" permission
- **Export**: Requires "Export CSV" permission

Contact your workspace admin if you don't have these permissions.

## Supported File Formats

### Supported Formats

Loyally supports three file formats for import:

| Format | Extension | Notes |
|--------|-----------|-------|
| **CSV** | .csv | Recommended, most compatible |
| **Excel** | .xlsx | Modern Excel format |
| **Excel (Legacy)** | .xls | Older Excel format |

### File Requirements

| Requirement | Value |
|-------------|-------|
| **Encoding** | UTF-8 recommended |
| **Record limit** | 10,000 records per file |
| **Structure** | First row must contain column headers |
| **Content** | One object type per file |

### CSV Best Practices

- **Delimiter**: Use comma (`,`) or semicolon (`;`)
- **Text qualifier**: Use double quotes (`"`) for text containing commas
- **Line endings**: Windows (CRLF) or Unix (LF) both supported
- **Empty values**: Leave cells empty, don't use "NULL" or "N/A"

### Excel Best Practices

When exporting from Excel:
- Remove formulas (export values only)
- Delete empty rows at the end
- Ensure no merged cells
- Use the first sheet only

### Large Datasets

For datasets larger than 10,000 records:
- Split into multiple files
- Or use the API import for unlimited records

**Note:** For very large migrations (100,000+ records), the API is significantly faster and more reliable than CSV imports.

## Field Mapping

### How Field Mapping Works

When you upload a file, Loyally analyzes your columns and attempts to match them to existing fields.

#### Automatic Mapping
Loyally tries to match columns based on:
- Column header names (exact or similar matches)
- Data type detection (dates, numbers, emails)
- Common field patterns

**Note:** **Quick tip:** Export a few rows from the object you want to import. The exported file will have the exact column names Loyally expects, making automatic mapping seamless during import.

#### Manual Mapping Options
For each column, you can:
- **Map to a field**: Select the matching Loyally field from a dropdown
- **Do not import**: Skip the column entirely (data won't be imported)

**Note:** **Fields must exist before import.** The import creates records, not fields. Create custom fields under **Settings → Data Model** before importing.

### Field Type Compatibility

Most field types available in the Data Model are supported for import. Files fields, Actor fields (such as **Created by**), relations that point to several object types, and one-to-many collection fields (such as **People** on a Company) cannot be imported. Many-to-one fields (such as **Company** on a Person) can be imported. For Rich Text fields, only the Markdown value is imported.

You can also import `id` values to either assign a specific ID to new records or update existing ones.

### Data Format Requirements

**Note:** **Some fields have special syntax.** We recommend downloading the sample file before preparing your import to see the expected syntax for each field type.

#### Address Fields
Address is a nested field with multiple columns. Some can be left empty.
- **Address / Address 1**: Street address line 1
- **Address / Address 2**: Street address line 2
- **Address / City**: City name
- **Address / State**: State or province
- **Address / Country**: Country name
- **Address / Post Code**: Postal/ZIP code

#### Array Fields
Use the following format:
```
["value1","value2"]
```

#### Boolean Fields
Use `true` or `false` (`yes` and `no` also work). Case does not matter. Any other value is imported as `false`.

#### Currency Fields
Currency is a nested field with two columns that **both must be filled**:
- **Amount / Amount**: The numeric value (e.g., `1234.56`)
- **Amount / Currency**: The currency code (e.g., `USD`, `EUR`)

#### Date Fields
Supported formats:
- `YYYY-MM-DD` (recommended)
- `MM/DD/YYYY`
- ISO 8601 format

Dates written with slashes are read month first, so `DD/MM/YYYY` is not supported.

#### Domain Fields
- The Companies **Domain Name** field stores only the domain: `https://www.domain.com/about` is imported as `domain.com`
- Map your domain column to **Domain Name / Link URL**. **Domain Name / Link Label** is optional
- Domains must be unique within the Companies object
- **Domains must be unique within the file to import**

#### Email Fields
- Must be valid email format
- Emails must be unique within the People object
- **Emails must be unique within the file to import**
- For additional emails: use **Emails / Primary Email** for the main email, and **Emails / Additional Emails** with this format:
```
["jane@loyally.example","jane.doe@loyally.example"]
```
- If the field has categories, use **Emails / Email Categories** to map each address to a category value. Addresses are matched in lowercase:
```
{"jane@loyally.example":"WORK","jane.doe@loyally.example":"PERSONAL"}
```

#### ID Fields
Specifying an `id` during import is optional. Loyally auto-generates one if not provided.

Use cases for mapping an `id` column:
- **Set a specific ID**: Choose the UUID for newly created records
- **Update existing records**: Match against existing records to update them instead of creating duplicates. In that case, it is recommended to not map the other unique fields: mapping only one unique field ensures a smoother import.

**Note:** If you provide an `id`, it must be in UUID format (e.g., `c776ee49-f608-4a77-8cc8-6fe96ae1e43f`).

#### JSON Fields
Use valid JSON format:
```
{"key":"value","key2":"value2"}
```

#### Links Fields
Similar to Domain fields:
- Fill both the label and URL columns: **Links / Link URL** and **Links / Link Label**
- Use full URL format: `https://example.com`
- For secondary links, use **Links / Secondary Links** column with this format:
```
[{"url":"https://loyally.example","label":"Loyally"}]
```

#### Multi-Select Fields
Use the option **API names** or display labels, in either of these formats:
```
["VALUE1","VALUE2"]
```
or `VALUE1,VALUE2`. Values that match no option can be matched to an option by hand in the column mapping step.
See here where to find the API names.

**Note:** New select options will not be created automatically by the import. They must be added under **Settings → Data Model** before importing.

**Warning:** **Import overwrites; it does not add.**

If a record already has `VALUE2` and `VALUE3` selected, and you import `["VALUE1"]`, the record will only have `VALUE1` after import. The previous selections are replaced, not merged.

#### Number Fields
- Numbers only
- Decimals use period: `1234.56`
- No thousands separators

#### Phone Fields
Phone is a nested field with multiple columns. If the calling code is empty, Loyally derives it from the number (and the country code, if provided)
- **Phones / Primary Phone Number**: The phone number (e.g., `4159095555`)
- **Phones / Primary Phone Country Code**: Country code (e.g., `US`)
- **Phones / Primary Phone Calling Code**: Dialing code (e.g., `+1`)

If the field has categories:
- **Phones / Primary Phone Category**: The category of the primary number. Values are matched to the field's categories by value or label (`MOBILE` or `Mobile`). Values that match no category can be matched to one by hand in the column mapping step.
- **Phones / Additional Phones**: Each additional number can carry an optional `category`:
```
[{"number":"698765432","callingCode":"+33","countryCode":"FR","category":"WORK"}]
```

#### Phone and Email Categories
Category columns are only offered for Phones and Emails fields that have categories turned on in their field settings, under **Settings → Data Model**. They use the same columns as a CSV export, so you can import an export back. New categories are not created by the import: a category that is not set up on the field is flagged as an error in the validation step.

#### Rating Fields
Use the API name format: `RATING_1`, `RATING_2`, `RATING_3`, `RATING_4`, `RATING_5`

#### Relation Fields
Please see our dedicated article: Import Relations Between Objects

#### Select Fields
Use the **API name** or the display label of the option:
```
VALUE1
```
Values that match no option can be matched to an option by hand in the column mapping step.
See here where to find the API names.
**Note:** New select options will not be created automatically by the import. They must be added under **Settings → Data Model** before importing.
#### Text Fields
- No special formatting required
- Leading/trailing spaces are trimmed

### Finding API Names

For Select and Multi-Select fields, the **API names** always match, even when display labels change or are translated.

#### How to Find API Names
1. Go to **Settings → Data Model**
2. Select the object and field
3. In the options card, open the **⋮** (More options) menu next to **Options** and choose **Show API values**
4. View the API name for each option

## Uniqueness Constraints

### Overview

Loyally enforces uniqueness on certain fields to prevent duplicate records and ensure data integrity. Understanding these constraints is essential for successful imports.

### Default Unique Fields

| Object | Unique Fields |
|--------|---------------|
| **People** | `id`, **Emails** (primary email) |
| **Companies** | `id`, **Domain Name** |
| **Custom objects** | `id` only (by default) |

**Note:** The `id` field is Loyally's internal identifier, auto-generated for each record. It uses UUID format (e.g., `c776ee49-f608-4a77-8cc8-6fe96ae1e43f`).

### Custom Unique Fields

You can define additional unique fields under **Settings → Data Model**:

1. Go to **Settings → Data Model**
2. Select the object
3. Click on a field
4. Enable **Unique** in field settings

#### Use Cases for Custom Unique Fields
- **External IDs**: Store IDs from other systems (Salesforce ID, HubSpot ID)
- **Business identifiers**: Employee numbers, customer codes
- **Alternative contact info**: LinkedIn profile, phone number

**Note:** The field name `id` is reserved for Loyally's internal ID. Use a different name like `externalId` or `legacyId` for external identifiers.

### Import Behavior

#### Creating New Records
If a unique field value doesn't exist, a new record is created.

#### Updating Existing Records
If a unique field value matches an existing record, that record is **updated** with the new data.
**Warning:** To **update existing records**, it is recommended to **only match one unique field**.

#### Soft-Deleted Records

**Warning:** **Deleted records count toward uniqueness.**

Soft-deleted records (visible under Command Menu → See deleted [Object]) are included in uniqueness checks. If you import a record with the same unique value as a deleted record, the deleted record will be **restored** with the new data.

### Duplicate Detection During Import

During the validation phase:
- Duplicates within your file are highlighted in yellow
- You can edit or remove duplicate rows from the UI before starting the import

### Best Practices

1. **Remove duplicates** from your file before importing
2. **Check for existing records** in Loyally before importing
3. **Use external IDs** when migrating from other systems
4. **Include unique fields** if you want to update existing records

## Error Handling & Validation

### Pre-Import Validation

After uploading your file and mapping fields, Loyally validates your data **before** importing. This allows you to catch and fix errors without affecting your existing data.

### How It Works

1. **Upload** your CSV file
2. **Map** your columns to Loyally fields
3. **Review** the potential errors highlighted in yellow
4. **Fix errors** directly in the UI
5. **Confirm** the import

### Error Display

Rows with issues are highlighted in **yellow**. You can:
- **Edit the cell directly** to fix the error
- **Remove the row** to skip it entirely

This inline editing saves time — no need to go back to your spreadsheet, fix errors, and re-upload.

### Common Error Types

#### Duplicate Values
**Cause**: A unique field (email, domain) appears twice in your file. A value that already exists in Loyally is not an error: the import updates that record.

**Fix**:
- Edit the duplicate value in the import UI
- Remove one of the duplicate rows

See Uniqueness Constraints for more details on how uniqueness is enforced.

#### Invalid Format
**Cause**: Data doesn't match the expected format (e.g., invalid email, wrong date format).

**Fix**: Edit the cell to use the correct format.

See Field Mapping for the expected format of each field type.

#### Missing Required Fields
**Cause**: A required field is empty.

**Fix**: Enter a value in the required field or remove the row.

#### Relation Not Found
**Cause**: The referenced record doesn't exist (e.g., a Company domain that wasn't imported).

**Fix**:
- Import the parent records first
- Or correct the reference value

See Import Relations for the correct import order and how to link records.

### Tips for Fewer Errors

1. **Download the sample** to see the expected format prior to importing your file
2. **Clean your data** in the spreadsheet first
3. **Import files in correct order** to import relations (Companies → People → Opportunities)
4. **Test with small batches** before full import
5. **Check for duplicates** before uploading
6. **Limit each file to 10,000 records**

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

## Export Your Data

### Overview

Export your workspace data to CSV for backups, reporting, or migration.

**Use cases:**
- **Regular backups** — keep copies of your data
- **External reporting** — analyze data in Excel, Google Sheets, or BI tools
- **Migration** — move data to another system
- **Bulk updates** — export, edit, and re-import to update records

### What You Need to Know

#### Export Limits
- An export stops if the file exceeds **1 GB** or takes more than **one hour** to generate
- Only **visible columns** are exported
- Only **filtered records** are exported (based on your current view)

**Note:** For very large exports, use filters to export in batches or use the API.

#### Permissions
You need the **"Export CSV"** permission to export data. Contact your workspace admin if you don't have this option.

### Step 1: Navigate to the Object

Go to the object you want to export:
- **People** — for contacts
- **Companies** — for organizations
- **Opportunities** — for deals
- **Custom objects** — any object you've created

### Step 2: Configure Your View

**Important:** The export includes only what's visible in your current view.

#### Add/Remove Columns
1. Click **Options → Fields** (or the **+** at the end of columns)
2. Check the fields you want to export
3. Uncheck fields you don't need

#### Filter Records (Optional)
If you only need a subset of data:
1. Click **Filter**
2. Add filter conditions (e.g., "Created date > January 1, 2024")
3. Only matching records will be exported

#### Sort Records (Optional)
1. Click a column header to sort
2. The export will follow your sort order

**Note:** **Create a dedicated export view.** Save a view specifically configured for exports so you don't need to reconfigure each time.

### Step 3: Export the Data

1. Click the **⋮** icon on the top right of the table
2. Select **Export View**
3. Choose where to save the CSV file
4. Wait for the download to complete

### What Gets Exported

| Included | Not Included |
|----------|--------------|
| All visible columns | Hidden columns |
| Records matching current filters | Filtered-out records |
| Custom field values | Fields not in the view |
| Record IDs | File attachments |
| Relation IDs | Images |

#### Relation Fields
Relation IDs are only exported on the **"many" side** of a relationship:

- **People export** includes a `companyId` column (People → Company relation)
- **Companies export** does NOT include `peopleIds` (Companies is the "one" side)

This means you can use the People export to re-import and maintain the Company link, but you'll need to re-import People after Companies to recreate the relationships.

### Exporting for Specific Purposes

#### For Backups
1. Create a view with **all fields** visible
2. Remove all filters to include all records
3. Export each object type separately
4. Store exports in a secure location
5. Set a recurring reminder (weekly/monthly)

#### For External Reporting
1. Include only the fields you need for analysis
2. Apply filters to focus on relevant data
3. Consider sorting by the field you'll analyze

#### For Bulk Updates
1. Export the records you want to update
2. Include the unique identifier (`email`, `domain`, or `id`)
3. Edit the exported file
4. Re-import to update records
See: How to Update Existing Records

#### For Migration
If you're exporting to migrate to another system:
1. **Export each object separately** — People, Companies, Opportunities, etc.
2. **Include ID fields** — these help maintain relationships
3. **Document field mappings** — note how Loyally fields map to your target system

### Handling Large Datasets

An export stops if the file exceeds 1 GB or takes more than one hour. For larger datasets:

#### Option 1: Export in Batches
1. Add a filter (e.g., "Created date" ranges)
2. Export the first batch
3. Change the filter
4. Export the next batch
5. Combine files in your spreadsheet

**Example filters for batching:**
- By date range (January, February, March...)
- By owner (Team member A, Team member B...)
- By status (Active, Inactive...)

#### Option 2: Use the API
The API has no record limit:
1. Get your API key from **Settings → Developers**
2. Use the GraphQL API to query records
3. Process results in your application

See: API Documentation

### Tips and Best Practices

#### Create Export Views
Save views configured specifically for exports:
1. Configure columns and filters
2. Click **Save as new view** (it appears once you change filters or sorts)
3. Name it "Export - [Purpose]"

#### Secure Your Exports
Exported files may contain sensitive data:
- Store in secure locations
- Delete old exports when no longer needed
- Be careful sharing export files

#### Check Before Exporting
Correct columns are visible
Filters are set correctly (or removed for full export)
You have Export permission

### FAQ

#### Why are some columns missing from my export?

Only visible columns are exported. Add the columns you need via **Options → Fields** before exporting.

#### Why doesn't my export have all records?

Check your filters. The export only includes records matching your current view filters. Remove filters to export all records.

#### Is there a limit on export size?

An export stops if the file exceeds 1 GB or takes more than one hour to generate. Use filters to export in batches, or use the API for larger datasets.

#### What format is the export file?

CSV (Comma Separated Values). Opens in Excel, Google Sheets, or any spreadsheet application.

#### Are relation IDs included?

Yes, but only on the "many" side of relationships. For example, a People export includes `companyId`, but a Companies export does not include people IDs.

#### Can I automate exports?

Not directly through the UI. Use the API to build automated export workflows.
