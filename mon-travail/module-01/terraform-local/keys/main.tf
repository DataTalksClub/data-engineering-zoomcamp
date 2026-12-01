terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "8.12.0"
    }
  }
}

provider "google" {
  # Configuration options
  project = "terraform-dez-515716"
  region  = "us-central1"
  credentials = "/workspaces/data-engineering-zoomcamp/mon-travail/module-01/terraform-local/keys/my-creds.json"
}
