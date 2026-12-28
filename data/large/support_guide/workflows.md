# Workflows

## Workflows

### Why Workflows Matter

Loyally was built to bring maximum flexibility to its users. Rather than forcing you to adapt your business processes to rigid, pre-built features, workflows enable you to build automations that create the CRM that best supports your unique business use cases.

Workflows are Loyally's in-app feature for building these automations. They give you the building blocks to create exactly what your business needs, when it needs it.

### What can I do with workflows?

We recommend building automations for two main purposes:

1. **Internal automations to facilitate your team's day-to-day**: Reduce the amount of manual entries and repetitive tasks that slow down your team.
2. **Bring data in and out of Loyally**: Connect Loyally via API calls and webhooks to your database and other tools.

### Building Your First Workflow

#### Step 1: Create a New Workflow
1. Go to **Workflows** in the **Automations** folder of the sidebar
2. Click **New Workflow**
3. Give your workflow a name

**Note:** You need a role with the **Workflows** permission to see and edit workflows. Ask an admin to grant it under **Settings → Members → Roles**.

#### Step 2: Add a Trigger
Every workflow starts with a trigger. Choose from:
- **Record events**: When a record is created, updated, deleted, permanently deleted, or restored
- **Schedule**: Run at specific times (daily, weekly, etc.)
- **Manual**: Triggered by a user action
- **Webhook**: Triggered by a webhook
- **App event**: When an installed app reports one of its events, such as a message received. These are listed under **Apps** in the trigger picker

#### Step 3: Add Actions
After your trigger, add one or more actions:
- **Create Record**: Add new records to any object
- **Update Record**: Modify existing record data
- **Delete Record**: Remove records from objects
- **Search Records**: Find records matching criteria
- **Create or Update Record**: Create or update based on matching criteria
- **Iterator**: Loop through arrays of records
- **Filter**: Control which records proceed
- **Delay**: Wait before continuing (duration or scheduled date)
- **Send Email**: Send emails via your connected account
- **Code**: Run custom JavaScript
- **HTTP Request**: Call external APIs
- **Form**: Get inputs from users within Loyally UI at the time of execution
- **AI Agent** (**Generate**, or one of your agents): Run intelligent AI tasks

#### Step 4: Test and Activate
1. Use the **Test** button to run your workflow with sample data (available for Manual triggers with Global availability, Schedule, and Webhook triggers)
2. Review the results to ensure it works as expected
3. Click **Activate** when ready

### Workflow Best Practices

- **Edit step names**: Rename your workflow steps to clearly describe what each one does. This helps with maintenance and makes it easier to hand off to coworkers
- **Leverage previous step data**: You can use fields from records returned by any previous step in your workflow
- **Start simple**: Begin with basic workflows and add complexity over time as you become more comfortable with the system
- **Plan before building**: Map out your workflow logic before you start building to avoid getting stuck halfway through

### Need Help?

**Tip:** Want help automating your workflows? Find a certified Loyally partner to design and build your automations end-to-end.

## Workflow Runs

### About Runs

A **Run** is a record of a workflow execution. Every time a workflow is triggered—whether by a record event, schedule, manual action, or webhook—a new run is created.

### Viewing Runs

#### From the Workflow Editor
1. Open the workflow you want to monitor
2. Open the **Runs** tab
3. See a list of recent runs with their status

#### From the Workflow Runs View
1. Go to **Workflow Runs** in the **Automations** folder of the sidebar
2. View runs across all workflows
3. Filter by status, workflow, or date

### Run Statuses

| Status | Description |
|--------|-------------|
| **Enqueued** | Workflow is queued and waiting to start |
| **Running** | Workflow is currently executing, including while it waits on a Delay action or Form submission |
| **Completed** | Workflow finished successfully |
| **Failed** | Workflow encountered an error and stopped |
| **Stopping** | A stop was requested and the run is ending |
| **Stopped** | Workflow was stopped with the **Stop** command |

### Run Details

Click on any run to see:
- **Status**: Current state of the run
- **Started at**: When the run began
- **Duration**: How long the run took
- **Trigger data**: The input that started the workflow
- **Step outputs**: Data returned by each step
- **Error messages**: If the run failed, what went wrong

### Step-by-Step Execution

Each run shows the progression through your workflow:
1. See which steps completed successfully
2. Identify where failures occurred
3. View the data passed between steps
4. Debug issues by examining step inputs and outputs

### Error Handling

When a run fails:
1. Open the failed run
2. Find the step that caused the failure
3. Check the error message for details

Common issues:
- Missing required fields
- Invalid data format
- External API errors
- Permission issues

### Re-running Workflows

If a run fails, you can:
- Select the run and use **Retry** to run its failed steps again. Retry reuses the settings saved with that run, so configuration changes only apply to new runs
- Fix the underlying issue and wait for the next trigger
- For manual workflows, trigger again with the same or updated data
- Review the workflow logic to prevent future failures

### Performance Tips

#### Managing Run History
- Completed and failed runs are deleted automatically after 14 days
- Only the 1,000 most recent completed or failed runs are kept per workflow
- Export run data if you need to keep records

#### Monitoring Best Practices
- Check runs regularly after activating new workflows
- Review failed runs to identify patterns

## Workflow Versions

### About Versions

Every time you activate a workflow, a new version is created. This allows you to track changes over time and revert to previous configurations if needed.

### Version Statuses

| Status | Description |
|--------|-------------|
| **Draft** | Being edited, not yet published |
| **Active** | Live version responding to triggers |
| **Deactivated** | Previously active but manually stopped |
| **Archived** | Past versions kept for history |

### Working with Drafts

When you edit an active workflow, your changes are saved as a **draft**. The active version continues to run while you work on updates.

Once you're done editing, you can:
- **Activate**: Publish the draft as the new active version (the previous version is archived)
- **Discard Draft**: Delete the draft and keep the current active version

### Version History

#### Viewing Past Versions
1. Open the workflow
2. Click **See Versions** to open the version list in the side panel
3. See all previous versions with timestamps

#### Restoring a Version
1. Find the version you want to restore
2. Click **Restore**
3. The version is copied to a new draft (if a draft already exists, confirm with **Override Draft**)
4. Make any necessary updates
5. Activate when ready

### Best Practices

#### Version Management
- Activate only when ready for production
- Keep meaningful changes between versions
- Document major changes in workflow names or descriptions
- Test in draft mode before activating

#### Reverting Changes
- If a new version causes issues, restore the previous version
- Use the version history to track what changed
- Always test restored versions before activating

### Common Workflows

#### Quick Edit
1. Make minor changes to an active workflow
2. Test in draft mode
3. Activate the new version

#### Major Revision
1. Use the previous version as a starting point
2. Make significant changes in draft
3. Thoroughly test all scenarios
4. Activate when confident

#### Rollback
1. Identify the issue with the current version
2. Find the last working version in history
3. Click **Restore**
4. Activate to restore the old behavior
