module "network" {
  source      = "../../modules/network"
  name_prefix = "cardano-prod"
}

module "compute" {
  source       = "../../modules/compute"
  cluster_name = "cardano-prod-cluster"
}

module "storage" {
  source                  = "../../modules/storage"
  snapshot_retention_days = 30
}

module "observability" {
  source                    = "../../modules/observability"
  prometheus_retention_days = 60
}

module "secrets" {
  source        = "../../modules/secrets"
  rotation_days = 14
}
