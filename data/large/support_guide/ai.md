# AI

## AI

### Features

Currently, Loyally offers:

#### 1. AI Chatbot

A conversational assistant that understands your context and has access to all your Loyally data.

**Key capabilities:**
- **Full data access**: Query any record, relationship, or metric your role can access (using the chatbot requires the **Ask AI** permission)
- **Page context awareness**: Reference "this company" or "this opportunity" based on where you are in Loyally
- **Natural language**: Ask questions and get answers without navigating menus

**Example prompts:**
- "What opportunities are closing this month?"
- "Which deals have been in Negotiation for more than 30 days?"
- "Summarize my interactions with this person"

#### 2. AI Agents in Workflows

Extend your workflows with AI-powered actions and autonomous agents.

**Key capabilities:**
- **AI actions**: Use AI to enrich data, classify records, generate summaries, and more
- **Autonomous agents**: Let agents execute multi-step tasks within a workflow
- **Custom prompts**: Define exactly how AI should process your data

**Use cases:**
- Automatically categorize inbound leads
- Enrich company data from public sources
- Generate follow-up email drafts based on meeting notes
- Score opportunities based on engagement patterns

#### 3. AI on settings forms

Describe what you want and let AI fill a settings form for you. The forms for fields, objects, indexes, webhooks, roles, validation rules and skills show a floating AI input.

**How it works:**
- **Fill the form**: Type your request in the AI input and AI fills the matching fields
- **Refine**: Ask a follow-up to adjust the values
- **Your edits win**: If you change a field while AI is working, Loyally keeps your edit
- **You save**: AI never saves the form. Review the values, then save the form as usual

Using AI on settings forms requires the **Ask AI** permission on your role.

### Permissions and Access Control

AI agents are managed through the existing permissions system:

1. Go to **Settings → Members → Roles**
2. Configure which data each AI agent can access
3. Set read/write permissions per object

This ensures AI agents respect your data governance policies and only access what they need.

- Follow our GitHub for development updates
- Join our Discord to share feedback and feature requests

## AI Chatbot

### Overview

Ask questions in natural language and the assistant retrieves and explains your CRM data for you.

Using the chatbot requires the **Ask AI** permission on your role. The assistant acts with your own permissions.

### Capabilities

| Feature | Description |
|---------|-------------|
| **Natural language queries** | Ask questions in plain English instead of building filters |
| **Full data access** | Query records, relationships, and metrics your role can access |
| **Page context** | Reference "this company" or "this opportunity" based on your current view |
| **Conversational** | Follow-up questions maintain context from previous queries |

### Example Interactions

#### Finding Records
- "Show me all opportunities over $50,000"
- "Find contacts I haven't emailed in 2 weeks"
- "List companies in the healthcare industry"

#### Getting Insights
- "What's my total pipeline value?"
- "How many deals closed last month?"
- "Which stage has the most stuck opportunities?"

#### Using Page Context
- "Summarize my interactions with this person" (on a contact page)
- "What opportunities are linked to this company?" (on a company page)
- "When was this deal last updated?" (on an opportunity page)

## Permissions & Access Control

### Overview

AI agents respect your existing permission structure. This is particularly important for teams who want to control exactly what automated AI processes can access or modify in their workspace.

### Assign a Role to an AI Agent

1. Go to **Settings → Members → Roles**
2. Click on the role you want to assign
3. Open the **Assignment** tab
4. In the **Assigned Agents** section, click **+ Assign to agent**
5. Select the AI agent from the list
6. Confirm the assignment

The **Assigned Agents** section only appears when **Assignable to Agents** is turned on in the role's **Settings** tab.

### Why Assign Roles to AI Agents?

| Benefit | Description |
|---------|-------------|
| **Security** | Limit what data AI agents can access or modify |
| **Compliance** | Ensure AI only processes the data it needs |
| **Control** | Prevent unintended actions from AI automations |
| **Auditability** | Track which actions were performed by which agent |

**Note:** For AI agents running within workflows, role assignment ensures the agent cannot access or modify data outside its intended scope—even if the workflow has broader permissions.
