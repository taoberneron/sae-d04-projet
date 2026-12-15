# KVM seul, sans Proxmox

*Auteur : Tao · Dates : 08/12, 11/12 · Temps passé : ≈ 3 h 00 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Pour voir ce que Proxmox ajoute, on a monté KVM seul dans une VM (kvm-nu), avec libvirt et l'interface web Cockpit. On y a créé une VM, pris un snapshot, fait un clone, puis on l'a migrée vers Proxmox.

## Ce qu'on a fait

### 1. Créer la machine KVM

Une VM Debian, kvm-nu, avec KVM, libvirt et Cockpit installés dedans.

![fig30-kvm-nu](img/fig30-kvm-nu.png)

La VM kvm-nu (1), qui fait tourner KVM seul. Le cadre 2 montre ses 8 cœurs et 16 Gio de mémoire. Le cadre 3 montre son adresse, 10.202.67.15.

### 2. Créer une VM, un snapshot et un clone

Dans kvm-nu, on a créé la VM debian-kvm, pris un snapshot, puis fait un clone.

![20261208-1103_cockpit-machines-virtuelles](img/20261208-1103_cockpit-machines-virtuelles.png)

Cockpit, l'interface web de KVM seul. On voit les deux VM créées : debian-kvm (arrêtée, pour l'export vers Proxmox) et son clone debian-kvm-clone (en marche).

### 3. Migrer la VM vers Proxmox

On a arrêté debian-kvm, copié son disque sur [pve-sae](installation-proxmox.md) et créé la VM 240 avec ce disque. Elle démarre sous Proxmox.

## Résultat

| Mesure | Résultat |
|---|---|
| Installation de KVM, libvirt et Cockpit | 168 s |
| Création d'une VM jusqu'au premier ping | 16 s |
| Snapshot, puis retour au snapshot | 1,5 s, puis 2,1 s |
| Clone | 1,6 s |
| Migration de KVM vers Proxmox | 26 s, de l'arrêt à l'écran de connexion |

Ce qu'on en retient : KVM seul marche, mais il n'a ni [cluster](cluster.md), ni [haute disponibilité](haute-disponibilite.md), ni sauvegarde intégrée. Proxmox utilise le même moteur et ajoute tout cela. Le clone a d'abord perdu son réseau : sa configuration gardait l'ancienne adresse MAC.

## Preuves

- Code [Ansible](ansible.md) : [kvm_nu](../roles/kvm_nu) · [08-kvm-nu.yml](../playbooks/08-kvm-nu.yml)
