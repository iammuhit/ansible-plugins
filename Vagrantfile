# -*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/jammy64"

  config.vm.network "private_network", ip: "198.168.50.15", bridge: "en0: Wi-Fi (AirPort)"
  config.vm.network "public_network", type: "dhcp"
end
