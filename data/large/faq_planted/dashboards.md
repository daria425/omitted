# Dashboards FAQ

## Dashboards FAQ

### Common questions

#### Can I create private dashboards?

No, dashboards are currently visible to everyone with access to your Loyally workspace. Private dashboards are not yet available.

#### Why do my metrics look different from my colleague's?

Dashboards currently display data based on the viewer's timezone. If you're in different regions (e.g., APAC vs. US), you may see slightly different numbers for the same dashboard. We're working on adding a timezone setting per dashboard to ensure consistent data across teams.

#### Can I export my dashboard?

Exporting dashboards is not available at the moment. This feature is on our roadmap.

#### Can I share dashboards with external users?

No, sharing dashboards with users outside your Loyally workspace (non-Loyally users) is not currently supported.

#### How do I add a dashboard to my favorites?

Open the dashboard you want to favorite, then click the heart icon (**Add to Favorites**). Favorites are personal—they won't affect other users.

#### What's the difference between tabs and widgets?

- **Tabs** organize your dashboard into sections (like pages within the dashboard)
- **Widgets** are the individual visualizations (charts, numbers, iFrames) within each tab

Structure: Dashboard → Tabs → Widgets

#### Can I filter an entire dashboard at once?

Dashboard-level filters are not available yet, but this feature is on our roadmap. Currently, you need to apply filters to each widget individually.

#### Are gauge charts available?

Not yet. Gauge charts are on our roadmap and will be added in a future release.

#### How do I duplicate a dashboard?

1. Make sure you're in view mode (not editing)
2. Open the command bar with **Cmd + K** (or **Ctrl + K** on Windows)
3. Select **Duplicate Dashboard**

#### How often does dashboard data refresh?

Widgets update automatically as your CRM data changes:
- Real-time updates for most metrics
- Use the refresh button for a manual update if needed
- Historical data is preserved for trend analysis

## Widget FAQ

### Common questions

#### How do I show percentages instead of counts?

Three options:

- **Percent empty/not empty**: Under Data on display, select Percent empty or Percent not empty
- **Ratio**: For Select, Multi-select or True/False fields, enable Ratio to show a specific option as a percentage of all records
- **Suffix**: For aggregate charts, add `%` as a Suffix in Style settings

#### What's the difference between grouped and stacked bars?

When using **Group by**, you can display series two ways:

- **Grouped**: Bars side by side—best for comparing exact values
- **Stacked**: Bars on top of each other—best for showing composition

Toggle **Stacked bars** (or **Stacked lines**) in Style settings to switch.

#### Why can't I see Sum or Average options?

Available operations depend on **field type**:

- **Number fields**: Sum, Average, Min, Max
- **Date fields**: Earliest, Latest (aggregate charts only)
- **True/False fields**: Count true, Count false

If you don't see an option, check that you've selected a compatible field type.

#### Why are some settings grayed out or missing?

Many settings only appear when prerequisites are met:

- **Date granularity**: Select a date field first
- **Group by, Legend, Stacked**: Set Source first
- **Legend, Stacked toggles**: Set Group by first

If a setting is missing, configure its prerequisite first.

#### What does 'No data' mean?

The chart found no records matching your configuration.

**To fix:** Remove or adjust filters, verify you selected the correct Source object, or check that records exist for your date range.

#### What does 'Invalid Configuration' mean?

A required setting is missing or incompatible.

**To fix:** Ensure Source is set, Data on display is configured, and any required grouping fields are selected.

#### What does 'Undisplayed data' mean?

Your data exceeds display limits (100 bars, 100 data points, or 100 slices).

**To fix:** Add filters to narrow your data, or change date granularity from Day to Week or Month.

#### Why is one axis showing no data?

The selected field has no values for the records in your filter, or the field type doesn't match the expected data.

**To fix:** Try a different field, or check that records have values for the selected field.
