{{/*
Pinned startingCSV for a subscription name, from .Values.pinnedOperators.
Usage: {{ include "ai501.startingCSV" (dict "root" $ "subscription" "rhods-operator") }}
*/}}
{{- define "ai501.startingCSV" -}}
{{- $sub := .subscription -}}
{{- range .root.Values.pinnedOperators -}}
{{- if eq .subscription $sub }}{{ .csv }}{{ end -}}
{{- end -}}
{{- end -}}

{{/*
installPlanApproval + startingCSV lines for a Subscription spec.
Usage: {{- include "ai501.subscriptionPin" (dict "root" $ "subscription" "rhods-operator") | nindent 2 }}
*/}}
{{- define "ai501.subscriptionPin" -}}
installPlanApproval: {{ .root.Values.installPlanApproval }}
{{- $csv := include "ai501.startingCSV" . }}
{{- if $csv }}
startingCSV: {{ $csv }}
{{- end }}
{{- end -}}
