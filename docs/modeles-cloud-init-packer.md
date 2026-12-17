# Modèles de VM : cloud-init et Packer

*Auteur : Tao · Dates : 09/12, 17/12 · Temps passé : ≈ 3 h 26 (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Un modèle Debian 13 avec cloud-init (VM 9000) permet de créer des VM identiques en quelques secondes, chacune avec son nom, sa clé SSH et son adresse. Packer construit le même modèle automatiquement (VM 9001), avec l'agent QEMU et node_exporter déjà installés.

## Ce qu'on a fait

### 1. Créer un modèle avec cloud-init

Le modèle 9000 part de l'image officielle Debian 13. cloud-init règle chaque clone à son premier démarrage.

![fig22-cloudinit](img/fig22-cloudinit.png)

Le modèle 9000 (1) et ses réglages cloud-init (2 et 3) : utilisateur debian, aucun mot de passe, connexion par clé SSH, adresse en DHCP. Chaque VM clonée reçoit ces réglages à son premier démarrage.

### 2. Construire le même modèle avec Packer

Packer crée le modèle 9001 tout seul, avec l'agent QEMU et node_exporter déjà installés.

### 3. Cloner et tester

Deux clones du 9001 ont démarré avec des noms et adresses différents, et l'un a été migré à chaud.

## Résultat

| Mesure | Résultat |
|---|---|
| Modèle 9000 | créé en 9 s |
| Modèle 9001 par Packer | construit en 3 min 19 s |
| Deux clones du 9001 | noms, adresses et identifiants différents |
| [Migration à chaud](migration-a-chaud.md) d'un clone | 10 s, 14 ms de coupure |

## Preuves

- Code [Ansible](ansible.md) : [vm_template](../roles/vm_template) · [10-template.yml](../playbooks/10-template.yml)
