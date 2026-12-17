# Ansible

*Auteur : Alex (code écrit par Tao et Alex avec l'aide de l'IA) · Dates : du 09/12 au 17/12 · Temps passé : ≈ 10 h 00 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

On ne connaissait pas Ansible avant la SAE. On l'a découvert en cours de route : on voulait comprendre comment on peut décrire une installation dans des fichiers, puis la refaire sans tout recliquer. On n'est pas entrés dans tous les détails. Le but était de comprendre le principe et de l'essayer sur de vraies étapes de notre infrastructure.

## Ce qu'on a fait

### 1. Installer Ansible

Ansible s'installe sur le poste d'administration, pas sur les serveurs. Il se connecte ensuite aux machines par SSH (Linux, Proxmox) ou par WinRM (Windows).

```
python3 -m venv ~/.venv-ansible
source ~/.venv-ansible/bin/activate
pip install ansible-core ansible-lint
```

L'installation par Homebrew sur le Mac était trop lente, on est passés par pip.

### 2. Lister les machines

Un fichier d'inventaire donne le nom et l'adresse de chaque machine, rangées par groupes (le serveur physique, les nœuds du [cluster](cluster.md), les services).

```yaml
pve_cluster:
  hosts:
    pve-n1: { ansible_host: 10.202.67.51 }
    pve-n2: { ansible_host: 10.202.67.52 }
    pve-n3: { ansible_host: 10.202.67.53 }
```

On a d'abord vérifié qu'Ansible joignait bien toutes les machines avec `ansible all -m ping`.

### 3. Décrire une étape dans un playbook

Un playbook dit quelles machines configurer et avec quel rôle. Un rôle regroupe les tâches d'une fonction (l'heure, le cluster, la sauvegarde…).

```yaml
- name: Serveur NTP sur pve-sae
  hosts: ntp_server
  roles:
    - ntp_server
```

Les fichiers `.j2` des rôles sont des modèles : Ansible remplace les variables (adresses, noms) avant de copier le fichier sur la machine.

### 4. L'essayer sur l'infrastructure

On a lancé quelques playbooks sur le serveur 1 : la sauvegarde, le modèle de VM, le [SDN](sdn-vxlan.md), l'ajout d'un nœud et les cibles de supervision. Le test le plus parlant : [pve-n4](pve-n4.md) a été supprimé puis recréé par Ansible en 5 min 24 s. Sur le serveur 2, Alex a écrit deux rôles pour Windows (supervision et création de VM [Hyper-V](hyper-v.md)), sans les lancer.

## Résultat

| Mesure | Résultat |
|---|---|
| Machines jointes par Ansible | 7 sur 7 |
| Vérification des playbooks (ansible-lint) | 0 erreur |
| Playbooks lancés sur le serveur 1 | 5, et un deuxième passage ne change rien |
| [pve-n4](pve-n4.md) recréé | 5 min 24 s |

Ce qu'on retient : Ansible demande du temps au début, mais une étape écrite une fois se refait à l'identique. Les tests de panne et l'installation de Proxmox sont restés manuels.

## Preuves

- Code Ansible : [inventaire](../inventory/hosts.yml) · [playbooks](../playbooks) · [rôles](../roles)
- Rôles Windows du serveur 2 (vérifiés avec `ansible-lint`, jamais lancés) : [windows_exporter](../roles/windows_exporter) · [hyperv_vm](../roles/hyperv_vm) · [inventaire](../inventory/serveur2/hosts.yml) · [20-windows-exporter.yml](../playbooks/20-windows-exporter.yml) · [21-hyperv-vm.yml](../playbooks/21-hyperv-vm.yml)
