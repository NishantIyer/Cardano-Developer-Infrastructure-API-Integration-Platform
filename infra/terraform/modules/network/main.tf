terraform {
  required_version = ">= 1.5.0"
}

variable "name_prefix" {
  type = string
}

resource "null_resource" "network_contract" {
  triggers = {
    name_prefix = var.name_prefix
    phase       = "5"
  }
}

output "network_contract_id" {
  value = null_resource.network_contract.id
}
