output "container_name" {
  value = docker_container.notes_api.name
}

output "api_url" {
  value = "http://localhost:${var.external_port}"
}

