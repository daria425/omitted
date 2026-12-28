# Legal FAQ

## Legal FAQ

### Data residency and international transfers

#### In which country and region would our workspace data, attachments, logs, and backups be stored?

Loyally Cloud runs on AWS servers located in Frankfurt, Germany.

#### Can the hosting region be contractually fixed for our workspace?

Hosting region selection will be available starting in 2027, initially for new workspaces. Users will be able to request a region change for an existing workspace at a later date. Alternatively, you can reach out to our Partners to help you set up your instance.

#### Which sub-processors may process or access our CRM data, and in which countries are they located?

A list of all sub-processors is available in our Trust Center.

#### What safeguards apply to international data transfers?

EU Standard Contractual Clauses, together with the UK Addendum and Swiss amendments, apply to international transfers of data outside the EU, including transfers to all sub-processors.

### Data Processing Agreement and legal roles

#### Where can we find the current Data Processing Agreement?

You can generate your signed DPA at https://{your-domain}/settings/legal/dpa (e.g. https://getting-started.loyally.example/settings/legal/dpa).

#### Is the DPA available on every plan?

Yes. The standard DPA is available on every plan and can be signed in one click from the Data Processing Agreement page (`/settings/legal/dpa`, also linked from Settings → General → Privacy). Changes to the standard terms, such as a different contracting entity or custom notification deadlines, are available on the Enterprise plan.

#### Does Loyally act as the data processor for merchant and contact information stored in the CRM, while our company remains the data controller?

As per our Privacy Policy, Loyally acts as the data processor for merchant and contact information stored in the CRM, while your company remains the data controller.

#### Is CRM content ever used to train Loyally or third-party AI models?

No. Loyally does not have its own AI model and does not train any model on your data. The AI providers used by default on Loyally Cloud (Azure OpenAI, OpenAI, Anthropic and Mistral) do not train on it under their terms. Some optional models, such as Google Gemini, and TypeSafe (used by the workflow Classify action) are only used if an admin enables them; their terms are listed in our Trust Center.

#### Can AI processing be kept in the EU, or limited to providers that keep no data?

Yes. In Settings → General → Privacy, set the processing region to EU only and turn on Zero data retention. Loyally then only uses models whose provider meets both, and refuses any request it cannot route that way. Fewer models are available with these settings, and some cost more.

#### If optional AI processing exists, can it be fully disabled for our workspace?

No data is sent to an AI provider unless someone in your workspace runs AI: the AI chat, an AI agent, or an AI step in a workflow. To block AI entirely, set a workspace AI usage limit of 0 in Settings → Billing → Limits, which applies to every member, admins included. You can also remove the Ask AI permission from your editable roles in Settings → Members → Roles; the built-in Admin role always keeps it.

### Security and access controls

#### Is encryption used in transit and at rest, what are your key-management practices, and how is tenant data isolated?

All data is encrypted in transit and at rest. Tenant data is isolated through a schema-per-tenant setup, and encryption keys are periodically rotated.

#### Which Loyally personnel or sub-processors may access customer workspaces, for what purposes, and how is access approved and logged?

Loyally's engineering and support teams may access customer workspaces to investigate and resolve issues. Workspace owners control this: support access can be disabled at any time in Settings → General → Privacy, and it stays off until you turn it back on. Support access requires two-factor authentication on Loyally's side, and on plans with audit logs each session is recorded in them. While someone from Loyally is impersonating you, the session also appears with an Impersonation label in Settings → Profile → Devices.

#### Can members of our workspace impersonate each other?

Members whose role has the Impersonate permission can view the workspace as any other member, including workspace admins, so only grant it to roles you trust. You control who has this permission in Settings → Members → Roles.

#### How long are audit logs kept?

Audit logs are available on the Enterprise plan and on Organization (Early) on Loyally Cloud, and on the Organization plan when self-hosting. You can set how long they are kept in Settings → General → Security.

#### What is your incident-notification process and target notification timeframe following a confirmed security incident affecting our data?

In the event of a confirmed personal data breach affecting your data, we will notify you without undue delay, targeting no later than 72 hours from verification of the incident, as set out in section 4.6 of our DPA. Our notification will include, to the extent known at the time: the nature of the breach, the categories and approximate volume of data and individuals affected, likely consequences, and the remediation and mitigation measures taken or planned. We will provide updates as the investigation progresses.

### Data retention and deletion

#### When an individual CRM record is deleted, when is it removed from active systems?

When a record is deleted, it is first soft-deleted and can still be restored. It is permanently deleted and removed from active systems once the retention period elapses or a user manually destroys it.

#### How long are soft-deleted records kept in the system?

By default, soft-deleted records are kept for 14 days, after which they are permanently removed from the system. The retention period for soft-deleted records can be changed in Settings → General → Security.

#### How long may that record remain in backups or technical logs?

A removed record remains in backups for 30 days, after which it is permanently deleted.

#### When a workspace is closed or full deletion is requested, what exact timeline applies to production data, attachments, logs, and backups?

When a workspace is deleted, its data is removed from live systems within approximately 90 days of service termination, and usually much sooner. Back-up and archival copies are then overwritten or purged within a further 90 days, after which all data is permanently deleted. Throughout both periods the data is isolated from any operational use. On request, we can provide written certification once the purge is complete. See clause 4.9 of your Data Processing Agreement for the full terms.

#### During any backup-retention period, is deleted data isolated from operational access and use?

Yes, during any backup-retention period, deleted data is isolated from operational use.

#### Are any categories of data retained longer for legal, billing, fraud-prevention, security, or audit purposes? If so, which categories and for how long?

For more info about data retention, you can request our Data Management and Retention Policy available in our Trust Center.

#### Can Loyally provide written confirmation when a full deletion request has been completed?

We acknowledge erasure requests and provide written confirmation once deletion is complete.

### Backups and resilience

#### What are the backup frequency and retention period?

Backups are created continuously with snapshots taken daily, and the retention period is 30 days.

#### What are the recovery-point objective and recovery-time objective for Loyally Cloud?

RTO and RPO are both 6 hours (as per our DPA).

#### Are backups encrypted and stored in the same region as the primary workspace data?

All backups are encrypted and stored in geographically separate locations within the same jurisdiction (e.g. within EU for EU data).

### Compliance

#### Is Loyally GDPR compliant?

Yes, Loyally is GDPR compliant.

#### Is Loyally SOC 2 compliant?

Yes, Loyally is SOC 2 compliant.

#### Is Loyally HIPAA compliant?

No, Loyally is in the process of becoming HIPAA compliant.

### Licensing

#### If I change the code to add features only for internal use by my team, do I have to publish those changes?

No. Running a modified version for your own team is not distribution, so no publication obligation arises. The AGPL's network clause applies when people outside your organization interact with your modified instance over the network.

#### If I create a separate front end and use Loyally as a backend as-is, do I have to publish those changes?

No. Your front end is your own, separate work, and talking to Loyally through its APIs does not change that. Since Loyally itself is unmodified, there is nothing to publish.

#### If I change the code to add features to re-sell it, do I have to publish those changes?

Yes, since you're modifying code to distribute it to others, you're required to publish those changes. If you don't want to publish your changes, you can obtain Organization license.

#### Are applications built on Loyally required to be AGPL licensed?

Applications that only interact with Loyally via its published APIs/SDKs can be licensed under terms of your choice (see the “Loyally Application Exception” in the repository LICENSE). Loyally itself is mostly AGPLv3, and some packages (including the Loyally SDK) are MIT licensed.

If you have more questions, please check our Terms and Conditions, Privacy Policy and Trust Center. If your questions are still unanswered, send them to contact@loyally.example or via support chat.
