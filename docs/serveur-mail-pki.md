# Serveur mail et autorité de certification

*Auteur : Tao · Dates : 14/12 · Temps passé : ≈ 25 min (détail dans le [journal](journal.md))*

[Retour au rapport](../RAPPORT.md)

Les alertes arrivent sur un serveur mail à nous, srv-mail (Postfix et Dovecot), sans sortie vers Internet. On les lit en IMAPS avec Thunderbird. Une autorité de certification du labo signe les certificats de srv-mail et des 5 Proxmox : plus d'avertissement de sécurité dans le navigateur.

## Ce qu'on a fait

### 1. Créer le serveur mail

La VM srv-mail reçoit les mails d'[Alertmanager](supervision.md).

![fig31-srv-mail](img/fig31-srv-mail.png)

La VM srv-mail (1). Le cadre 2 montre qu'elle tourne sur [pve-sae](installation-proxmox.md), le cadre 3 son adresse 10.202.67.18. Le cadre 4 est la note : Postfix et Dovecot, pour recevoir les alertes d'Alertmanager.

### 2. Recevoir une alerte

On a arrêté un service sur [pve-n4](pve-n4.md) : le mail d'alerte, puis le mail de fin d'alerte, sont arrivés dans Thunderbird.

![fig32-thunderbird](img/fig32-thunderbird.png)

Les deux mails reçus dans Thunderbird. À gauche, l'alerte (FIRING, cadres 1 et 3) reçue le 14/12 à 10:09, pour pve-n4 (4). À droite, la fin d'alerte (RESOLVED, cadres 5 et 7) reçue à 10:14.

### 3. Signer les certificats

Une autorité de certification du labo signe les certificats de srv-mail et des 5 Proxmox.

![fig35-certificat](img/fig35-certificat.png)

Le certificat de l'interface web de pve-sae. Le cadre 1 montre qu'il est signé par SAE-D04 Lab CA, notre autorité. Le cadre 2 donne ses dates : du 14/12/2026 au 13/12/2028. Le cadre 3 montre les noms qu'il couvre : l'adresse 10.202.67.1, pve-sae et pve-sae.[taoalex.lan](domaine-ad-dhcp-gpo.md).

### 4. Faire confiance à l'autorité

On a ajouté l'autorité sur le Mac : le navigateur n'affiche plus d'avertissement.

![fig36-trousseau](img/fig36-trousseau.png)

Le trousseau du Mac (1 et 2). Le cadre 3 montre l'autorité SAE-D04 Lab CA, le cadre 4 qu'elle est marquée comme fiable. Le navigateur accepte donc les certificats qu'elle a signés, sans avertissement.

## Résultat

| Mesure | Résultat |
|---|---|
| Création de srv-mail | 3 min 30 s |
| Mail d'alerte | reçu 98 s après la coupure d'un service |
| Mail de fin d'alerte | environ 5 min après |
| Envoi depuis une autre machine | refusé |
| Certificats | acceptés sur srv-mail et sur les 5 Proxmox |

## Preuves

- Code [Ansible](ansible.md) : [monitoring](../roles/monitoring)
