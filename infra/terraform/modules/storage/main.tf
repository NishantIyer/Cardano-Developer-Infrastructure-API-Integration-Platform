variable "snapshot_retention_days" {
  type    = number
  default = 14
}

resource "null_resource" "storage_contract" {
  triggers = {
    snapshot_retention_days = tostring(var.snapshot_retention_days)
    purpose                 = "chain-and-index-data"
  }
}

output "storage_contract_id" {
  value = null_resource.storage_contract.id
}
