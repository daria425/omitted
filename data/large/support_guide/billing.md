# Billing

## Billing

### At a glance

| Plan  | Key Features |
|------|--------------|
| **Free (Self-Hosted)** | All Pro CRM features plus custom roles, AI on your own provider keys, community support |
| **Pro (Cloud)** | Everything apart from the Premium features (custom roles, row-level permissions, SSO and more), personal AI usage, 1 workspace credit per user per month, email and chat support |
| **Organization (Cloud)** | All from Pro + the Premium features, 2x more personal AI usage, 2 workspace credits per user per month, free Call Recorder hours and LinkedIn accounts |
| **Enterprise (Cloud)** | All from Organization + SSO, audit logs, index management, 5x more personal AI usage than Pro, 4 workspace credits per user per month, priority support |
| **Organization (Self-Hosted)** | All from Free + the Premium features (row-level permissions, SSO and more), Loyally team support, not required to publish your custom code as open-source before distributing |

### Quick answers

**Where do I manage billing?**
Go to **Settings → Billing** to view your plan, update payment methods, and access invoices.

**Can I use Loyally for free?**
Yes! Self-host Loyally and get all Pro features at no cost.

**How do I upgrade?**
Go to **Settings → Billing → Plans** and click **Upgrade to** on the plan you want, or click **Switch to annual** in **Settings → Billing**.

For more questions, see the Billing FAQ.

## Pricing Plans

### Overview

Loyally offers flexible pricing to fit teams of all sizes, whether you prefer cloud hosting or self-hosting. See current prices on loyally.example/pricing.

### Cloud Plans

#### Pro (Cloud)
For one team:
- All core CRM features
- Email and calendar sync
- Workflows and automations
- **Admin** and **Member** roles
- Personal AI usage: about 100 AI tasks per member per week
- 1 workspace credit per user per month
- LinkedIn messaging: $7 per account per month
- Email and chat support
- API calls: 50 per minute

**Note:** Premium features (custom roles, row-level permissions, SSO and more) are not included in the Pro plan.

#### Organization (Cloud)
For teams that need to control access and keep data accurate:
- Everything in Pro
- Personal AI usage: about 200 AI tasks per member per week
- 2 workspace credits per user per month
- Call Recorder: 10 free hours per user per month, shared by the workspace
- LinkedIn messaging: 1 free account per member
- **Premium features**: custom roles, row-level permissions, validation rules, usage limits and a custom domain
- Email and chat support
- API calls: 100 per minute

#### Enterprise (Cloud)
For companies that need more control and priority support:
- Everything in Organization
- Personal AI usage: about 500 AI tasks per member per week
- 4 workspace credits per user per month
- Call Recorder: 20 free hours per user per month, shared by the workspace
- SSO (SAML/OIDC), audit logs with custom log retention of up to 3 years, and index management
- Priority support

See Credits for how personal AI usage and workspace credits work.

#### Early Cloud Plans
Subscriptions that started before the current plans keep their price and terms for as long as they stay on them. The Plans page tags these plans **Early**. Once you switch away from one, you can't pick it again.
- **Organization (Early)** with personal AI usage (the previous Organization plan): about 500 AI tasks per member per week, 4 workspace credits per user per month, 20 free Call Recorder hours per user per month, the Premium features, SSO, audit logs, index management and priority support. LinkedIn messaging costs $7 per account per month.
- **Pro (Early)** and **Organization (Early)** without personal AI usage: 5 workspace credits per month (50 per year on yearly billing). Both include index management. Pro (Early) keeps custom roles with field-level permissions. Organization (Early) adds the Premium features, SSO, audit logs and priority support.

### Self-Hosted Plans

#### Free (Self-Hosted)
Host Loyally on your own infrastructure at no cost:
- All Pro CRM features, plus custom roles
- AI runs on your own AI provider keys, without personal AI usage or workspace credits
- Community support via Discord
- Full control over your data

#### Organization (Self-Hosted)
For teams who need premium features while self-hosting:
- Everything in Free
- **Premium features**: row-level permissions, SSO and more
- Loyally team support
- No requirement to publish custom code as open-source before distributing

### Premium Features

Premium features are available on the Organization and Enterprise plans on Cloud, and on the Organization (Self-Hosted) plan:
- **Custom roles**: Roles beyond Admin and Member, with object and field permissions (on Cloud, Pro (Early) keeps them too; self-hosted instances include them on every plan)
- **Row-level permissions**: Fine-grained access control at the record level
- **Validation rules**: Block saves that break a rule you define
- **Usage limits for members, API keys and apps**: Cap what each of them can spend
- **Custom domain**: Serve your workspace from your own domain (also available on self-hosted instances)
- **Unlimited workspaces**: Create as many workspaces as you want (self-hosted only)
- **Private source code**: No requirement to publish changes to a publicly available repository (self-hosted only)

On Cloud, these features are included in the Enterprise plan and in Organization (Early), but not in the current Pro and Organization plans:
- **SSO integration**: Single Sign-On with your identity provider (also on Organization (Self-Hosted))
- **Audit logs**: Check what each workspace member has been doing (also on Organization (Self-Hosted))
- **Index management**: Create custom indexes to speed up queries (also on Pro (Early); self-hosted instances include it on every plan)

### Switching Plans

#### Switch to Another Plan
1. Go to **Settings → Billing → Plans**
2. Click **Upgrade to** a higher plan, or **Switch to** a lower one
3. Review the summary and confirm

An upgrade applies immediately, with a prorated charge for the rest of your current billing period. A switch to a lower plan applies at the end of your current billing period. During a trial, the switch applies immediately and your trial continues.

Before you confirm, the summary lists the features the new plan doesn't include. When the new plan keeps logs for a shorter time, older logs are deleted.

#### Switch to Yearly Billing
1. Go to **Settings → Billing**
2. Click **Switch to annual**
3. Save with annual billing

#### Switch to Monthly Billing
1. Go to **Settings → Billing**
2. Click **Downgrade to monthly**
3. Save with monthly billing

### Get an Organization Key

The Organization (Self-Hosted) plan runs on your own infrastructure. To get started, install Loyally with Docker Compose, then follow the steps below to activate your Organization license.

If you already have a self-hosted Loyally instance, you can get your Organization key directly from its settings:

1. Go to **Settings → Admin Panel → Organization**

2. Click **Get Organization Key**
3. When you are redirected to Stripe, enter your payment details and confirm
4. When your Organization key is displayed, paste it into the Organization settings page and activate the Organization license

## Credits

### What are credits?

Workspace credits are a single balance, shared by the whole workspace, that powers everything we run on your behalf that has a real cost: **workflow automations**, **AI agents**, and the **AI chat**. Instead of juggling separate quotas for "automation runs" and "AI tokens," you have one simple balance to keep an eye on. On the Pro, Organization and Enterprise plans, AI chat first uses each member's personal AI usage.

**1 credit = \$1 of usage.** A credit is just a dollar of work, so your balance is easy to reason about — no abstract units to convert.

### How far does a credit go?

Cost scales with the work. Everyday automation and quick AI messages cost a tiny fraction of a credit; large, multi-step AI agent tasks cost more. Here's the rough shape:

| What you do | Roughly costs | What that means |
|-------------|---------------|-----------------|
| Run a standard workflow step (search, create, or update records) | \$0.0001 | **10,000 runs per credit** |
| Trigger an app's logic function | \$0.0001 + \$0.0001 per second of runtime | **Thousands of runs per credit** |
| Call an external API or run a code node | A small fraction of a credit | Thousands per credit |
| Send a quick AI chat message or simple AI step | A fraction of a cent | Hundreds per credit |
| Run a large AI agent task (e.g. "configure 10 workspace objects") | Can run to **~\$1 or more** | A few per credit |
| Run an AI web search | A fixed per-search cost | Hundreds of searches per credit |

**Note:** For most teams, standard automations are effectively free — you'll only make a noticeable dent in your balance when you lean on AI features or run heavy code nodes. That's by design: the included credits are meant to let you build without watching a meter.

**Note:** Not every app charges for its runs. Call Recorder, Last Contact, Fathom and Granola react to every email, calendar event and recording imported into your workspace, and Slack runs on every Slack event its bot subscribes to, so their logic function runs are free. You are still charged for the metered work they do, such as recorded call minutes or the AI credits behind Slack assistant answers.

### How logic function runs are metered

Logic function pricing mirrors AWS Lambda: a flat charge per invocation plus a duration charge for the time your code actually runs, billed per millisecond.

- **Per invocation**: \$0.0001
- **Per duration**: \$0.0001 per second of runtime (\$0.0000001 per millisecond)

A typical function that finishes in under a second costs at most double the flat invocation charge. Long-running functions pay for the compute they use: a function running for a full minute adds \$0.006, and one hitting the 15-minute timeout adds \$0.09. A function that times out is billed for its full elapsed time, just like on AWS.

For apps with server routes, the resolver runs against the app owner's workspace balance. A target function dispatched to another workspace is billed separately to that workspace.

### How AI usage is metered

When an action calls an AI model, we measure the exact tokens used and price them at **the model provider's published rates**, then convert that dollar amount straight into credits — so what you spend tracks the real cost of the work, not a marked-up internal rate. A short chat message costs a fraction of a cent. A large agent task — say, configuring 10 workspace objects — makes many model calls over a growing context, so it can add up to a dollar or more. You're billed for what you actually use, down to the token.

Cost varies by model: a lightweight model is dramatically cheaper per message than a top-tier reasoning model. You can see the per-action breakdown — including which model was used — in **Settings → Billing** by clicking **View usage**.

### What's included

Every subscription includes **workspace credits**, shared by the whole workspace. The amount depends on your plan and your number of users:

| Plan | Included Credits | Equivalent Usage |
|------|------------------|------------------|
| Pro | 1 per user per month | ~\$1 of usage per user each month |
| Organization | 2 per user per month | ~\$2 of usage per user each month |
| Enterprise | 4 per user per month | ~\$4 of usage per user each month |
| Organization (Early) with personal AI usage | 4 per user per month | ~\$4 of usage per user each month |
| Other Early plans | 5 per month, or 50 per year on yearly billing | ~\$5 of usage each month, or ~\$50 each year |

On yearly billing, the allowance covers the whole year: 12 credits per user on Pro, 24 on Organization and 48 on Enterprise.

These credits are designed to cover everyday automation comfortably. One credit covers about 10,000 standard workflow steps or hundreds of quick AI messages, though a handful of large, multi-step agent tasks can use them up faster. You can add a credit pack at any time (see below).

### Personal AI usage

On the Pro, Organization and Enterprise plans, each member also gets a weekly AI allowance of their own. AI chat and web search use it before workspace credits:

| Plan | Personal AI Usage |
|------|-------------------|
| Pro | About 100 AI tasks per member per week |
| Organization | About 200 AI tasks per member per week |
| Enterprise | About 500 AI tasks per member per week |
| Organization (Early) with personal AI usage | About 500 AI tasks per member per week |

An AI task is one chat request with the default model; smarter models use more. The allowance renews every Monday at 00:00 UTC. AI agents in workflows always run on workspace credits.

When a member runs out, their chats continue on workspace credits until the allowance renews. To pause their chats instead, a member with the **Billing** settings permission can turn off **Use workspace credits after a member reaches their limit** in **Settings → Billing**. Other Early plans have no personal AI usage, so AI chat runs on workspace credits.

### Credit rollover

Included credits on the Pro, Organization and Enterprise plans are spent first and renew each billing period. They don't roll over.

Unused credits from a credit pack, and the included credits of Early plans without personal AI usage, roll over automatically to the next billing period.

- **Cap**: Rollover is capped at one period's allocation, so these credits never add up to more than twice what a period provides.
- **Visibility**: The **Credits** section in **Settings → Billing** shows which credits come from your plan and which from your credit pack, and how much can roll over.

### Monitoring usage

Keep track of your balance and where it's going:

1. Go to **Settings → Billing**
2. See your **remaining credits** and **usage for the current period**
3. Click **View usage** to drill into the breakdown and see which workflows and AI actions are consuming credits — and which models AI actions used

Reviewing this regularly makes it easy to spot a heavy workflow early and decide whether to optimize it or top up.

### Need more credits?

If you run out, or want a buffer before a big automation push, you can add a credit pack at any time. Packs cost \$1 per credit, from \$20 per month, and renew with your subscription:

1. Go to **Settings → Billing**
2. In the **Credits** section, click **Manage**, or one of the **Increase to \$…** shortcuts
3. Pick a credit pack and confirm

Purchased credits are added to your available balance immediately.

#### Buy one-time credits

To add credits once, without a recurring pack, click **Buy one-time credits** in the **Credits** section of **Settings → Billing**. Choose from 10 to 1,000 credits at \$1.20 per credit, before tax, then confirm the purchase. Loyally charges your saved payment method once. One-time credits don't renew and don't expire.

If your bank asks you to confirm the payment, click **Confirm payment** and finish on the secure page that opens. The credits are added once the payment goes through.

The button appears only for members with the **Billing** permission, on an active subscription billed in USD and charged automatically to a saved payment method, with no cancellation scheduled.

## Usage Limits

### Overview

Set caps on AI, workflows, logic functions and email under **Settings → Billing → Limits**. Credits define how much your workspace can spend in total; a limit defines how much of that a given scope can spend, and how often it resets.

Viewing and changing limits requires the **Workspace** settings permission.

### What You Can Limit

| Usage | Operations | Measured in | Scopes |
|-------|------------|-------------|--------|
| **AI** | Chats, Agents, Web Search | Credits or operations | Workspace, member, API key, app |
| **Workflows** | Workflow Execution | Credits or runs | Workspace, app |
| **Logic functions** | Code Execution | Credits or runs | Workspace, app, logic function |
| **Email** | Email Send | Credits or emails | Workspace, member |
| **All usage** | Everything above, plus app charges | Credits | App |

**Note:** **All operations** caps everything the usage spends, whichever operation it came from. It is available wherever the usage can be measured in credits.

**All usage** puts one cap on everything an app spends: its logic functions, workflows, agents, AI calls and the credits it charges directly. It is the way to cap what an app costs you in total. It is not offered for the whole workspace, whose total is already capped by its credits.

### Meters and Periods

A limit counts either **credits**, the same unit as your balance, or **operations**, a raw count of messages, searches, runs or emails. Cap credits to control cost, operations to control volume.

| Period | Resets |
|--------|--------|
| **Day**, **Week**, **Month** | At the start of the next calendar period |
| **Billing period** | With your subscription, at the same time your credits renew |

**Billing period** is only available when the workspace has a subscription to follow.

### Plan Requirements

| What you cap | Plan |
|--------------|------|
| The whole **workspace** | Any plan |
| A **member**, **API key**, **app** or **logic function** | Organization or Enterprise (Cloud), Organization (Self-Hosted) |

Without the Organization plan or above, those scopes cannot be selected, and a limit already stored for one shows as **Deactivated** and is not enforced. It applies again as soon as the workspace is on a plan that covers it, with nothing to recreate.

### Create a Limit

1. Go to **Settings → Billing → Limits**
2. Click **New limit**
3. Under **Scope**, pick the usage and who it applies to
4. Under **Limit**, enter the amount, choose credits or operations, and pick the period
5. Click **Save**

The limit applies immediately and counts the usage already recorded in the current period.

#### Edit or Delete a Limit

Click a limit row to change its amount, period or scope. **Delete limit** sits in the danger zone of the edit page. Deleting a limit never extends your spend: your credit allowance and the other limits still apply.

### When a Limit Is Reached

The work is refused rather than queued, and only in that scope. The rest of the workspace keeps running.

Spending resumes on its own when the period resets. To unblock sooner, raise the limit or delete it.

**Note:** A limit is checked before an operation starts and debited once it completes, so an operation already in flight can take a counter slightly past its cap. Batched work such as a campaign send can overshoot by one batch.

### Monitoring

The **Limits** table shows what each limit has used in the current period. Overall consumption, including the breakdown by workflow and AI action, stays in **Settings → Billing**.
