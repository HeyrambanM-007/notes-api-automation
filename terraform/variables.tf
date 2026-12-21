variable "image_name" {
  type    = string
  default = "notes-api:latest"
}

variable "container_name" {
  type    = string
  default = "tf-notes-api"
}

variable "external_port" {
  type    = number
  default = 8082
}

