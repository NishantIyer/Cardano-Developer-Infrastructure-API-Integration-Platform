variable "prometheus_retention_days" {
  type    = number
  default = 30
}

resource "null_resource" "observability_contract" {
  triggers = {
    retention = tostring(var.prometheus_retention_days)
    stack     = "prometheus-grafana-alertmanager"
  }
}

output "observability_contract_id" {
  value = null_resource.observability_contract.id
}
