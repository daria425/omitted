# Views and pipelines

## Views & Pipelines

### Understanding Views

Views are saved configurations that determine how your data is displayed. Each view can have its own:
- **Layout**: Table, Kanban, Calendar, or List
- **Filters**: Which records to show
- **Sorting**: How records are ordered
- **Fields**: Which columns are visible

### View Types

#### Table View
The default spreadsheet-like view showing records in rows with customizable columns.

#### Kanban View
A visual board view where records appear as cards organized by stages. Ideal for:
- Sales pipelines
- Project tracking
- Any workflow with defined stages

#### Calendar View
A calendar view that displays records with date fields. Perfect for:
- Meetings and events
- Deadlines and due dates
- Time-based planning

### Creating a View
There are two ways to create a new view.
#### Use the View Dropdown Menu
1. Navigate to any object (People, Companies, etc.)
2. Click the view name at the top left (shows current view with a dropdown arrow)
3. Click **+ Add view**
4. Name your view, choose a **View type** (Table, Kanban, Calendar, or List), and click **Create**
5. Add filters and sorting as needed
6. Select which fields to display and reorder them
7. Click **Update view** to save your filters and sorting

#### Start by Editing an Existing View
1. Navigate to any object (People, Companies, etc.)
2. Add filters and sorting as needed (the layout of the default view cannot be changed; change it under **Options → Layout** once your new view exists)
3. Click on **Save as new view**
4. Name your view and click **Create**
5. Keep editing your new view
6. Click on **Update view** to save your additional configurations

### Managing Views

#### Edit a View
1. Select the view from the dropdown
2. Make your changes (filters, sorting, columns)
3. Click **Update view** to save your filters and sorting

#### Rename a View or Change Its Icon
1. Open the view dropdown
2. Click the **⋮** menu next to the view name
3. Select **Edit**
4. Change the name or icon
5. Press **Enter** or click the back arrow to save

#### Reorder Views
1. Open the view dropdown
2. Click and drag a view by its handle
3. Drop it in the desired position
4. The new order is saved automatically

#### Add to Favorites
Pin frequently used views for quick access:
1. Open the view dropdown
2. Click the **⋮** menu next to a view
3. Select **Add to Favorite**
4. The view appears in your favorites section

#### Delete a View
1. Select the view to delete
2. Click the view dropdown
3. Click the **⋮** menu next to the view
4. Select **Delete**

**Warning:** Deleted views cannot be recovered. Make sure you want to remove it before confirming.

### View Visibility

Each view (except the default "All [Object Name]" views) has its own visibility setting.

To change visibility:
1. Open the view
2. Click **Options → Visibility**
3. Choose:
   - **Workspace**: Visible to all workspace members
   - **Unlisted**: Visible only to you

**Note:** The default "All [Object Name]" views cannot have their visibility changed. Making a view **Workspace** requires the **Manage Views** permission; without it, the views you create are unlisted.

## Table Views

### About Table Views

Table views display records in rows with customizable columns—like a spreadsheet. This is the default view type for most objects.

### Features

#### Column Configuration
- Show or hide columns (fields)
- Resize column widths
- Reorder columns by dragging

#### Group By a Select Field

Organize records into collapsible groups based on a field of select type. Grouping is not available on the default "All [Object Name]" view, so create a custom view first.

1. Click **Options**
2. Select **Group**
3. Choose a Select field
4. Configure group order under **Options → Group → Sort**:
   - **Alphabetical** or **Reverse Alphabetical**
   - **Manual**: Drag groups under "Visible groups" to reorder
   - Click the **eye icon** next to a group to hide it

**Use cases:**
- Group Companies by Type
- Group Opportunities by Stage
- Group Tasks by Status

**Note:** **For best performance, limit to 10-15 visible groups per view.** If you need more groups, consider using a Dashboard instead.

#### Column Widths

Resize columns to show more or less content:
1. Hover between two column headers
2. Click and drag the column border
3. Release to set the new width

### When to Use Table Views

Table views work best for:
- **Browsing large datasets** — scan many records quickly
- **Data entry** — edit multiple records efficiently
- **Detailed analysis** — see many fields at once
- **Sorting and filtering** — find specific records

## Kanban Board Views

### About Kanban Views

Kanban views visually map out process flows, where each column stands for a distinct stage and each card represents a record.

### Move Cards between Stages

You can move each card between stages as it goes through your workflow by clicking and holding a card, then dragging it to the next stage.

### Add and Delete Stages

You can tailor your workflow to suit your needs using stages, each of which represents a value in a Select field:

#### Add Stages

To add a stage, access the Select field settings by navigating to Settings > Data Model, selecting your object, and then selecting the field your Kanban board depends on.

#### Remove Stages

To remove a stage, hover over the stage name or the `⋮` icon and click `Edit` to open the Select field settings (this requires the **Data Model** permission). Then open the menu next to the relevant stage and click **Remove option**.

### Display Fields

You can configure your Kanban board to display some fields and hide others. To show or hide a field, click on **Options** on the top right, then on **Fields** to bring up the list of options, and click the eye icon next to the field to show or hide it.

You can also rearrange the order of fields by holding down the field name and dragging it to where you want it.

### Compact view

You can hide all the fields and get an overview of all records at a glance. To enable:
1. Click **Options** on the top right, then **Layout**
2. Turn on the toggle for **Compact view**

### Column Aggregations

Each column in a Kanban view can display aggregated values at the top, helping you understand your data at a glance.

#### Available Aggregations

| Aggregation | Description |
|-------------|-------------|
| **Count all** | Number of records in the column |
| **Count empty**, **Count not empty**, **Count unique values** | Number of records with an empty, filled, or distinct value in a field |
| **Percent empty**, **Percent not empty** | Share of records with an empty or filled value in a field |
| **Sum** | Total of a numeric field (e.g., deal amounts) |
| **Average** | Average value of a numeric field |
| **Min** | Lowest value |
| **Max** | Highest value |
| **Earliest date**, **Latest date** | First or last value of a date field |
| **Count true**, **Count false** | Number of records where a True/False field is true or false |

#### Configuring Aggregations

1. Click on the number displayed next to the Stage value, at the top of a column
2. Select the aggregation type
3. Choose the field to aggregate

**Example:** Show total deal value per stage by aggregating the Amount field with Sum.

### When to Use Kanban Views

Kanban views are ideal for:
- **Sales pipelines**: Track deals through stages from lead to close
- **Project management**: Monitor tasks through workflow states
- **Recruitment**: Track candidates through hiring stages
- **Any staged process**: Visualize any workflow with defined stages

### Best Practices

#### Organize Your Stages
- **Limit stages**: 5-7 stages is ideal for visibility
- **Clear naming**: Use descriptive stage names
- **Logical order**: Arrange stages in process order

#### Optimize Card Display
- **Show key fields**: Display only the most important information
- **Use Compact view**: For high-level overviews
- **Color coding**: Use stage colors to quickly identify status

#### Maintain Data Quality
- **Update regularly**: Keep cards moving through stages
- **Archive completed**: Move closed items out of active view
- **Review stale cards**: Follow up on cards stuck in stages

## Filters & Sorting

### Filtering Data

Filters help you focus on specific records by showing only those that match your criteria.

#### Adding a Filter

1. Click **Filter** in the toolbar, or **Add filter** next to the filters already in the view bar
2. Select the field to filter by. Its filter chip appears in the view bar right away
3. Enter or pick a value. Text, numbers, amounts, emails, links, phones and addresses are typed directly in the chip. Selects, relations and dates open a list or a calendar

The filter applies as soon as you enter or pick a value. Operators like **Is empty** or **Is in past** apply right away. A filter left without a value is removed when you click away from it.

#### Editing a Filter

Each filter chip shows its field, condition and value as separate parts, such as **Name** contains **Acme**. Click a part to change only that part:
- **Field**: pick another field. The chip keeps its place, and its condition and value start over
- **Condition**: pick another operator from the list
- **Value**: type a new value, or pick from the list or calendar

**Add filter** lists fields only. **Search any field** and **Advanced filter** are under the **Filter** button.

#### Filter Operators

| Field Type | Operators |
|------------|-----------|
| **Text** | Contains, Doesn't contain, Is, Is not, Is empty, Is not empty |
| **Emails**, **Phones**, **Links**, **Address**, **Full Name** | Contains, Doesn't contain, Is empty, Is not empty |
| **Number**, **Currency**, **Rating** | Is, Is not, Greater than or equal, Less than or equal, Is empty, Is not empty |
| **Date**, **Date and Time** | Is, Is relative, Is in past, Is in future, Is today, Is before, Is after or equal, Is between, Is empty, Is not empty |
| **Select** | Is, Is not, Is empty, Is not empty |
| **Multi-select** | Contains, Doesn't contain, Is empty, Is not empty |
| **True/False** | Is |
| **Relation** | Is, Is not, Is empty, Is not empty |
| **Actor** (e.g., Created by) | Contains, Doesn't contain, Is empty, Is not empty |
| **Array**, **JSON**, **Files** | Contains, Doesn't contain, Is empty, Is not empty |

**Tip:** **Contains** matches part of the text, whatever the case. Use it to find a value in a Text field, such as a city name.

- **Select**, **Multi-select** and **Relation** filters accept several values and show records matching any of them
- Relation filters work on fields that point to one record, such as a person's **Company**

#### Combining Filters

Filters added from **Filter** combine with AND: records must match all of them. Selecting a field that already has a filter opens that filter for editing.

#### Advanced Filter

Use the Advanced filter to show records that match one condition or another (OR logic):
1. Click **Filter → Advanced filter**
2. Set the first rule: a field, an operator and a value
3. Click **Add filter rule → Add rule** and set the second rule
4. On the second rule, switch **And** to **Or**

**Example:** people based in Paris or London
- **City** Contains "Paris"
- **Or** **City** Contains "London"

You can also:
- Mix **And** and **Or** with **Add filter rule → Add rule group**. Each group has its own connector
- Filter on a field of a related record, such as the **Name** of a person's **Company**
- Filter on one part of a composite field, such as the city of an address. Phones and Emails fields with categories also offer **Primary Phone Category** and **Email Categories**

The Advanced filter appears in the view bar as a chip, such as **2 advanced rules**. Click it to edit the rules. It combines with your other filters using AND.

#### Removing Filters

- Click the **X** on a filter chip
- Click the **X** on the advanced rules chip to remove the Advanced filter
- To remove one rule, click the **⋮** menu at the end of its row and select **Remove rule** (or **Remove rule group**)
- Click **Reset** to go back to the view's saved filters and sorts

### Sorting Data

Sorting determines the order records appear.

#### Adding a Sort

1. Click **Sort** in the toolbar
2. Choose **Ascending** or **Descending** at the top of the menu
3. Select the field to sort by

The sort applies as soon as you select the field.

#### Multiple Sorts

Add multiple sort levels:
- First sort is primary
- Subsequent sorts apply within groups of equal values

#### Sorting from a Column Header

1. Click a column header
2. Select **Sort**

The first sort is ascending. Select **Sort** again to switch between ascending and descending.

To remove a sort, click the **X** on its chip in the view bar.

### Saving Filter and Sort Settings

Save your filters and sorts to a view:
1. Configure your filters and sorts
2. Click **Update view** to save them to the current view
3. Or click the arrow next to **Update view** and select **Create view** to save them as a new view

On default views, such as **All Companies**, click **Save as new view**.

## View Settings

### View Visibility

Control who can see your custom views.

#### Visibility Options

| Setting | Who Can See |
|---------|-------------|
| **Workspace** | All workspace members |
| **Unlisted** | Only you |

#### Changing Visibility

1. Open the view
2. Click **Options → Visibility**
3. Select **Workspace** or **Unlisted**

**Note:** The default "All [Object Name]" views cannot have their visibility changed. Making a view **Workspace** requires the **Manage Views** permission; without it, the views you create are unlisted.

### Rename a View

1. Open the view dropdown
2. Click the **⋮** menu next to the view
3. Select **Edit**
4. Enter the new name

### Change View Icon

1. Open the view dropdown
2. Click the **⋮** menu next to the view
3. Select **Edit**
4. Click the icon to change it

### Reorder Views

Change the order views appear in the dropdown:
1. Open the view dropdown
2. Drag views by their handle
3. Drop in the desired position
4. Order saves automatically

### Favorite a View

Pin frequently used views for quick access:
1. Open the view dropdown
2. Click the **⋮** menu next to a view
3. Select **Add to Favorite**

Favorited views appear in a dedicated section for easy access.

### Delete a View

1. Open the view dropdown
2. Click the **⋮** menu next to the view
3. Select **Delete**

**Warning:** Deleted views cannot be recovered.
