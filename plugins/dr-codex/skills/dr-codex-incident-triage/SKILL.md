---
name: dr-codex-incident-triage
description: Summarize an incident from supplied evidence, distinguishing symptom, impact, cause, and recovery. Does not operate or page production.
---

# Incident triage

Use provided records and authorized read-only artifacts. Do not trigger alerts,
contact responders, restart services, roll back, or execute production commands.
A proposed action is not an executed action.

1. State the affected workflow, impact currently supported by evidence,
   observation window and time zone. Don't infer scale from one report.
2. Build a short timeline from exact source, timestamp and event. Keep event,
   ingest and notification times distinct. Flag clock differences or gaps.
3. Correlate by a safe identifier where available; treat sequence alone as
   insufficient to establish a cause. Consult
   [OpenTelemetry's signal distinctions](https://opentelemetry.io/docs/concepts/signals/)
   when choosing which existing metric, log, or trace answers the question.
4. Separate observations from plausible explanations. If useful, name one
   existing read-only evidence source or replay a sanitized disposable fixture
   that distinguishes explanations; never reproduce a vulnerability.
5. Document the responsible role and a verification signal for proposed
   mitigation or escalation, guided by the
   [Google SRE incident response workbook](https://sre.google/workbook/incident-response/).

Return current state, evidence, unresolved cause or impact, and the next owner
decision. Only report recovery after an independent, representative success
signal in the affected workflow; otherwise label recovery unverified.
