# Records FAQ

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

Yes, if each row has a unique identifier, such as an email address. In multi-select fields, such as tags, the imported options are added to the ones already on the record.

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
