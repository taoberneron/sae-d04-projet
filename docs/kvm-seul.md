# KVM seul, sans Proxmox

*Auteur : Tao*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Créer la machine KVM

Une VM Debian, kvm-nu, avec KVM, libvirt et Cockpit installés dedans.

### 2. Créer une VM, un snapshot et un clone

Dans kvm-nu, on a créé la VM debian-kvm, pris un snapshot, puis fait un clone.

![20261208-1103_cockpit-machines-virtuelles](img/20261208-1103_cockpit-machines-virtuelles.png)

Cockpit, l'interface web de KVM seul. On voit les deux VM créées : debian-kvm (arrêtée, pour l'export vers Proxmox) et son clone debian-kvm-clone (en marche).
