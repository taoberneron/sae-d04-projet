# Cluster de test sae-cluster

*Auteur : Tao · Dates : 07/12, 08/12 · Temps passé : ≈ 1 h 16 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Pour tester le cluster, [CEPH](ceph.md) et la [haute disponibilité](haute-disponibilite.md) avec un seul serveur, on a installé Proxmox dans quatre VM (pve-n1 à [pve-n4](pve-n4.md)). Elles forment le cluster sae-cluster. Leur trafic passe sur un réseau à part, le VLAN 99. Avant les tests, chaque nœud a reçu un snapshot pour pouvoir revenir en arrière.

## Ce qu'on a fait

### 1. Créer les VM des nœuds

Chaque nœud est une VM avec Proxmox installé dedans, trois disques et deux cartes réseau.

![fig10-vm301-materiel](img/fig10-vm301-materiel.png)

La VM 301 porte le nœud pve-n1 (1). Le cadre 3 montre ses 4 cœurs en mode host, nécessaire pour faire tourner des VM dedans. Le cadre 4 montre ses trois disques : 32 Go pour le système, deux de 100 Go pour [CEPH](ceph.md). Le cadre 5 montre ses deux cartes : la salle, et le VLAN 99 réservé au cluster.

### 2. Former le cluster

On a créé sae-cluster sur pve-n1, puis joint les autres nœuds un par un.

### 3. Prendre un snapshot avant les tests

Les tests suivants coupent des nœuds exprès. On a pris un snapshot de chaque nœud pour pouvoir revenir en arrière.

![fig12-snapshots](img/fig12-snapshots.png)

Dans les snapshots de pve-n1 (1), le cadre 3 montre le snapshot « avant-tests » du 8 décembre à 08:46, avec la mémoire (RAM : Yes). On pouvait revenir à cet état si un test cassait le nœud.

## Résultat

| Mesure | Résultat |
|---|---|
| Nœuds | pve-n1 à pve-n3 le 7/12, [pve-n4](pve-n4.md) le 9/12 (4 vCPU, 16 Gio chacun) |
| Installation | entre 10 et 18 min par nœud |
| Jonction au cluster | 15 à 23 s par nœud |
| Quorum | 3 votes, puis 4 avec pve-n4 |
| Snapshots avant tests | 4 s par nœud |

## Preuves

- Code [Ansible](ansible.md) : [pve_cluster](../roles/pve_cluster) · [03-cluster.yml](../playbooks/03-cluster.yml)
