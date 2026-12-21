terraform {
  required_providers {
    docker = {
      source = "kreuzwerker/docker"
    }
  }
}

provider "docker" {}

resource "docker_image" "notes_api" {
  name         = var.image_name
  keep_locally = true
}

resource "docker_container" "notes_api" {
  name  = var.container_name
  image = docker_image.notes_api.image_id

  ports {
    internal = 5000
    external = var.external_port
  }
}

