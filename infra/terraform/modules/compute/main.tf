variable "cluster_name" {
  type = string
}

resource "null_resource" "compute_contract" {
  triggers = {
    cluster_name = var.cluster_name
    profile      = "api-gateway+integration-layer"
  }
}

output "compute_contract_id" {
  value = null_resource.compute_contract.id
}
