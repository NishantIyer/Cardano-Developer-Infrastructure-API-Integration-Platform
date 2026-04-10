module "network" {
  source      = "../../modules/network"
  name_prefix = "cardano-dev"
}

module "compute" {
  source       = "../../modules/compute"
  cluster_name = "cardano-dev-cluster"
}
