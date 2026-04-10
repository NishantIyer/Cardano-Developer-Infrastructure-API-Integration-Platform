variable "rotation_days" {
  type    = number
  default = 30
}

resource "null_resource" "secrets_contract" {
  triggers = {
    rotation_days = tostring(var.rotation_days)
    provider      = "vault-or-cloud-secret-manager"
  }
}

output "secrets_contract_id" {
  value = null_resource.secrets_contract.id
}
