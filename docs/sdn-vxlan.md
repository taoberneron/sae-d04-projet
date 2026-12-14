# Réseaux SDN en VXLAN

*Auteur : Tao · Dates : 09/12, 14/12 · Temps passé : ≈ 30 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le SDN de Proxmox crée des réseaux virtuels qui passent dans un tunnel VXLAN. La zone saevx relie les VM des nœuds du [cluster](cluster.md). La zone saez relie [pve-sae](installation-proxmox.md) au serveur 2 (passerelle gw-hv sur [Hyper-V](hyper-v.md)) par trois réseaux communs : SERVEURS (110), CLIENTS (120) et ADMIN (130). On n'a pas besoin de toucher au switch de la salle.

## Ce qu'on a fait

### 1. Relier les nœuds du cluster

La zone saevx crée un réseau privé entre les VM des nœuds, dans un tunnel VXLAN.

### 2. Relier pve-sae au serveur 2

La zone saez porte les trois réseaux communs jusqu'à gw-hv, sur [Hyper-V](hyper-v.md).


![proxmox-sdn-vnets](img/serveur2/proxmox-sdn-vnets.jpg)

Dans SDN, VNets (2), les trois réseaux vn110, vn120 et vn130 de la zone saez (1).

## Résultat

| Mesure | Résultat |
|---|---|
| Zone saevx | appliquée en 7 s sur les nœuds |
| Ping entre deux VM par le tunnel | 1,2 ms en moyenne |
| [Migration à chaud](migration-a-chaud.md) sur le tunnel | 10 s, 14 ms de coupure |
| Zone saez | appliquée en 2 s, trafic validé dans les deux sens avec gw-hv |

Le tunnel réduit la taille des paquets à 1 450 octets (MTU) : au-delà, ils sont refusés.

## Preuves

- Code [Ansible](ansible.md) : [sdn](../roles/sdn) · [11-sdn.yml](../playbooks/11-sdn.yml)
