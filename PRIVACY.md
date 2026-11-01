# Privacy Policy — Trace to Practice

Effective date: 2026-10-25  
Last updated: 2026-11-01<br>
Publisher: wssfk12138 (project maintainer)  
Contact: https://github.com/wssfk12138/trace-to-practice/issues

Trace to Practice is an Agent Skill for AI coding agents that may also be distributed in a skills-only plugin. It provides workflow instructions, reference material, and an optional Python indexer that runs on the user's computer. This policy explains how the plugin handles information. It does not replace the privacy policy of the AI client, model provider, or hosting service you choose to use.

## 1. Information the plugin processes

The plugin processes only the material you choose to provide:

- Conversation snapshots you select, which may contain thread, turn, and message identifiers, titles, user and assistant text, timestamps, tool names, and other fields present in the exported JSON.
- The input and output directory paths you specify.
- Generated local files such as task cards, an index, a quality report, and a manifest.
- Existing rule, project, or memory documents you authorize the agent to inspect or edit when applying findings, and relevant artifact evidence needed for those findings.

The indexer reads the input directory you specify and writes to the output directory you specify. It does not scan your device, read platform databases, access account configuration, or collect credentials.

Do not provide payment card data, protected health information, government identifiers, passwords, API keys, authentication secrets, or other restricted data. If your snapshots contain sensitive material, redact or exclude it before processing.

## 2. Purposes of use

The plugin uses the selected material to:

- Build an evidence index and candidate task cards.
- Help you compare original requirements, delivery, later feedback, and unresolved gaps.
- Suggest scoped improvements to agent rules, project documentation, skills, memory, or working habits.
- Apply and verify those improvements within your authorization, reusing existing documents where appropriate. The skill does not establish background monitoring or automatic memory writes.

The plugin does not use the material for advertising, behavioral profiling, model training, or unrelated purposes.

## 3. Collection, transmission, and recipients

The plugin does not collect or transmit your snapshots or generated outputs to the publisher. Its Python indexer makes no network calls, calls no model, and includes no analytics, telemetry, cookies, or tracking.

When you ask an AI client to read or analyze the material, that client and the model provider you selected may process the content under their own terms and privacy policies. They are independent services, not controlled by this plugin. GitHub processes repository, issue, and comment data under GitHub's terms when you visit the project or contact support through GitHub.

This also applies to locally stored memory or project documents read by the agent. Local storage does not guarantee local-only model processing. Bundled practice examples are fictional; private user records are not part of the public templates.

The publisher does not receive your local inputs or outputs through the plugin. Information you voluntarily post in a public GitHub issue is visible to others and is processed to respond to your request.

## 4. Retention

Local input snapshots and generated outputs remain on your device until you delete them. The publisher does not retain them. If you contact the project through GitHub, GitHub and the project retain the issue or comment according to GitHub's policies and project needs; you can request deletion of project-controlled content where applicable.

The plugin has no server-side storage and no account system.

## 5. Your controls

You control:

- Which snapshots, time range, projects, and fields to provide.
- Whether to redact names, paths, credentials, or other sensitive content before processing.
- Where to write outputs and when to delete them.
- Whether to use relative path mode, which avoids writing absolute local paths by default.
- Whether to share any report or issue content publicly.
- Whether to apply recommendations, which existing documents to change, and whether to keep a report-only result. You can revise or withdraw memory entries; removing an entry does not erase copies already processed or retained by your client or provider.

Review generated files before sharing them. Do not upload private snapshots, reports, or local paths to a public repository or issue.

## 6. Security

The plugin is designed to keep indexing local and to minimize data handling. No method is completely secure. Protect your device and output directories with appropriate access controls, and avoid processing material you are not authorized to use. The publisher cannot guarantee the security of third-party clients, model providers, or hosting services.

## 7. Children

The plugin is intended for a general professional audience and is not directed to children under 13. Do not use it to process children's personal data without appropriate authorization and safeguards.

## 8. International processing

The publisher does not transfer your local data. Your AI client or model provider may process content in other countries under its own terms. Check that provider's policies before providing material that is subject to location or transfer restrictions.

## 9. Changes to this policy

This policy may be updated when the plugin's data practices change. The effective date and the project repository will reflect the current version. Material changes will be noted in release notes where applicable.

## 10. Contact

For privacy questions or requests, open an issue at https://github.com/wssfk12138/trace-to-practice/issues. Do not include secrets or private conversation content in a public issue.
