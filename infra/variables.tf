variable "subscription_id" {
  type        = string
  description = "Azure subscription ID"
}

variable "location" {
  type        = string
  description = "Azure region for all resources"
  default     = "southindia"
}
variable "suffix" {
  type        = string
  description = "Short unique text added to globally unique names"
}