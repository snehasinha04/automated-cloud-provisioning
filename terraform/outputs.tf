output "vpc_id" {
  value = aws_vpc.main.id
}

output "public_subnet_id" {
  value = aws_subnet.public.id
}

output "security_group_id" {
  value = aws_security_group.web.id
}

output "availability_zone" {
  value = aws_subnet.public.availability_zone
}

output "instance_id" {
  value = aws_instance.web.id
}

output "instance_state" {
  value = aws_instance.web.instance_state
}