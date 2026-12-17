# Quatrième nœud pve-n4

*Auteur : Tao · Dates : 09/12, 16/12, 17/12 · Temps passé : ≈ 38 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Le quatrième nœud a été ajouté au [cluster](cluster.md) par [Ansible](ansible.md), avec une ISO de Proxmox qui s'installe toute seule. Le 16 décembre, on l'a supprimé puis recréé de la même façon, pour prouver que l'ajout d'un nœud se refait sans intervention.

## Ce qu'on a fait

### 1. Ajouter le nœud par Ansible

Un playbook crée la VM, lui donne une ISO de Proxmox qui s'installe toute seule, puis la joint au [cluster](cluster.md).

### 2. Vérifier dans le cluster

pve-n4 apparaît comme quatrième nœud, avec sa voix.

### 3. Supprimer et recréer le nœud

Le 16/12, on a supprimé pve-n4 puis relancé le playbook, pour prouver qu'on peut le refaire sans intervention.

## Résultat

| Mesure | Résultat |
|---|---|
| Jonction au [cluster](cluster.md) | 23 s, 4 votes, quorum atteint |
| [Migration à chaud](migration-a-chaud.md) vers pve-n4 | 10 s, 28 ms de coupure |
| Deuxième passage du playbook | aucun changement |
| Recréation complète le 16/12 | 5 min 24 s, de 08:59:32 à 09:04:56 |

## Preuves

- Code [Ansible](ansible.md) : [pve_node_vm](../roles/pve_node_vm) · [12-nouveau-noeud.yml](../playbooks/12-nouveau-noeud.yml) · [host_vars](../inventory/host_vars)
