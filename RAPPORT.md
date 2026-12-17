# Rapport technique : migration d'un ESXi vers Proxmox VE et Hyper-V

SAÉ 3.DevCloud.04 · Tao Berneron et Alexandre Dimopoulos · BUT R&T 2e année, IUT de Béziers · décembre 2026

Ce rapport est le deuxième niveau du rendu. La [synthèse](README.md) tient sur une page ; ce rapport détaille ce qui a été fait et mesuré ; chaque section renvoie à une annexe du dossier [docs](docs) qui donne les captures, le code et les preuves.

## Sommaire

1. [Contexte et périmètre](#1-contexte-et-périmètre)
2. [Architecture finale](#2-architecture-finale)
3. [Solution 1 : Proxmox VE](#3-solution-1--proxmox-ve)
4. [Solution 2 : Hyper-V](#4-solution-2--hyper-v)
5. [Migration depuis VMware](#5-migration-depuis-vmware)
6. [Autres solutions testées](#6-autres-solutions-testées)
7. [Comparatif technique](#7-comparatif-technique)
8. [Comparatif financier](#8-comparatif-financier)
9. [Gestion de projet](#9-gestion-de-projet)
10. [Usage de l'IA](#10-usage-de-lia)
11. [Bilan et remise à blanc](#11-bilan-et-remise-à-blanc)
12. [Glossaire](#12-glossaire)
13. [Liste des annexes](#13-liste-des-annexes)

## 1. Contexte et périmètre

L'entreprise fait tourner ses serveurs sur un seul hyperviseur VMware [ESXi](docs/esxi-vcenter.md). Le prix des licences VMware augmente depuis le rachat par Broadcom ; le CTO veut des alternatives et une recommandation chiffrée.

| Élément | Détail |
|---|---|
| Matériel | 2 serveurs HPE ProLiant DL360 Gen10 Plus, 2 processeurs Xeon Silver 4310 (24 cœurs), 128 Go de RAM, 6 SSD de 960 Go chacun |
| Point de départ | serveur 2 en [ESXi](docs/esxi-vcenter.md) 8.0.1 avec un vCenter 8.0.1 et quatre VM : srv-docker ([GLPI](docs/glpi-nfs.md)), srv-debian (partage NFS), srv-win (Windows Server) et srv-veeam (sauvegarde) |
| Répartition | Tao : serveur 1 (Proxmox VE). Alex : serveur 2 (ESXi, puis [Hyper-V](docs/hyper-v.md)). Ensemble : réseau commun, comparatifs, rendu |
| Hors périmètre | achat de licences, matériel supplémentaire, réseau de la salle (switch de l'IUT, sans VLAN possible) |

Détail : [ESXi et vCenter](docs/esxi-vcenter.md), [GLPI et NFS](docs/glpi-nfs.md).

## 2. Architecture finale

![Schéma du réseau](docs/img/synthese/fig6-reseau.png)

*Figure 1. Schéma du réseau au 16/12/2026. Le tunnel VXLAN relie la zone SDN de Proxmox à gw-hv, qui fait passerelle pour les trois VLAN communs.*

Le switch de la salle n'est pas à nous : les trois VLAN communs passent donc dans un tunnel [VXLAN](docs/sdn-vxlan.md) entre Proxmox et [Hyper-V](docs/hyper-v.md). Toutes les machines prennent l'heure sur srv-win, qui la prend sur [pve-sae](docs/installation-proxmox.md), car le réseau de l'école bloque le [NTP](docs/ntp.md) sortant de Windows.

| Réseau | Adresses | Rôle |
|---|---|---|
| Salle 202 | 10.202.67.0/24 (dans 10.202.0.0/16) | serveurs et VM de service, pas de DHCP |
| VLAN 110 SERVEURS | 10.10.110.0/24 | réseau commun aux deux hyperviseurs |
| VLAN 120 CLIENTS | 10.10.120.0/24 | postes clients, DHCP par srv-win |
| VLAN 130 ADMIN | 10.10.130.0/24 | administration |
| VLAN 10 et 20 | 192.168.10.0/24, 192.168.20.0/24 | [labo DHCP](docs/reseau-labo-dhcp.md) isolé sur [pve-sae](docs/installation-proxmox.md) |
| VLAN 99 | 10.99.0.0/24 | trafic du [cluster](docs/cluster.md) et de [CEPH](docs/ceph.md), isolé |

Détail : [SDN et VXLAN](docs/sdn-vxlan.md), [labo DHCP](docs/reseau-labo-dhcp.md), [heure](docs/ntp.md), [Isomesh](docs/isomesh.md), [LibreNMS](docs/librenms.md).

## 3. Solution 1 : Proxmox VE

[pve-sae](docs/installation-proxmox.md) (10.202.67.1) : Proxmox VE 9.3.1 sur deux SSD en miroir ZFS, les VM sur les quatre autres en RAID 10 ZFS, [sauvegarde de toutes les VM](docs/sauvegarde.md) chaque nuit à 3 h. Un [cluster de test](docs/cluster.md) de quatre nœuds (des VM de pve-sae) sert à prouver ce qu'un seul Proxmox ne peut pas faire : [migration à chaud](docs/migration-a-chaud.md), [haute disponibilité](docs/haute-disponibilite.md) et stockage réparti [CEPH](docs/ceph.md) (trois copies de chaque donnée).

![Le cluster de test](docs/img/synthese/fig1-cluster.jpg)

*Figure 2. Le cluster de test : quatre nœuds, CEPH en HEALTH_OK.*

| Test | Date | Résultat |
|---|---|---|
| [Migration à chaud](docs/migration-a-chaud.md) d'une VM | 08/12 08:48 | 11 ms d'arrêt, 10,8 s en tout |
| Même chose sur le réseau [SDN VXLAN](docs/sdn-vxlan.md) | 09/12 | 14 ms d'arrêt |
| Panne brutale d'un nœud ([HA](docs/haute-disponibilite.md)) | 08/12, coupure à 09:08:59 | VM relancée, service revenu en 2 min 59 s |
| Panne d'un disque puis d'un nœud [CEPH](docs/ceph.md) | 08/12 09:17 à 09:32 | 0 ping perdu |
| [Sauvegarde puis restauration](docs/sauvegarde.md) | 08/12 09:36 | 11,9 s puis 6,7 s |
| Coupure d'une [machine supervisée](docs/supervision.md) | 14/12 | alerte reçue par mail en 1 min 38 s |
| [pve-n4](docs/pve-n4.md) supprimé puis recréé par [Ansible](docs/ansible.md) | 16/12 08:59 à 09:04 | 5 min 24 s |

Les disques ont été mesurés avec [fio](docs/performances-fio.md) le 08/12, en lecture et écriture aléatoires de blocs de 4 ko :

![IOPS](docs/img/synthese/performances-disque.png)

*Figure 3. IOPS en lecture et écriture aléatoires de 4 ko. VirtIO va environ 4 fois plus vite que le SATA émulé ; CEPH est bas parce que ses nœuds tournent sur le même serveur physique.*

[srv-monitor](docs/supervision.md) surveille 24 cibles sur 24 avec Prometheus, dont les trois machines Windows du serveur 2, et les affiche dans Grafana. Alertmanager envoie un mail à [srv-mail](docs/serveur-mail-pki.md) quand une machine tombe. [LibreNMS](docs/librenms.md) découvre seul les liens du réseau par LLDP (34 liens).

Détail : [installation](docs/installation-proxmox.md), [cluster](docs/cluster.md), [CEPH](docs/ceph.md), [migration à chaud](docs/migration-a-chaud.md), [haute disponibilité](docs/haute-disponibilite.md), [sauvegarde](docs/sauvegarde.md), [supervision](docs/supervision.md), [fio](docs/performances-fio.md), [modèles](docs/modeles-cloud-init-packer.md), [pve-n4](docs/pve-n4.md), [serveur mail et certificats](docs/serveur-mail-pki.md), [Ansible](docs/ansible.md).

## 4. Solution 2 : Hyper-V

Le 14/12, une fois ses VM parties sur Proxmox, le serveur 2 a été réinstallé en Windows Server 2025 avec [Hyper-V](docs/hyper-v.md) (HV-ALEX, 10.202.67.3) : un SSD système, un RAID 1 pour les VM en service, un RAID 5 pour le reste. srv-win et srv-veeam y sont revenues, parce que la licence Windows, obligatoire pour des VM Windows, inclut Hyper-V.

| VM | Adresse | Rôle |
|---|---|---|
| srv-win | .12 | contrôleur du domaine [taoalex.lan](docs/domaine-ad-dhcp-gpo.md) : AD, DNS, DHCP du VLAN 120, heure, GPO |
| srv-veeam | .16 | [Veeam](docs/veeam.md), sauvegarde des VM (jointe au domaine sans changer de nom, car la base Veeam est liée à ce nom) |
| gw-hv | .21 | passerelle du réseau commun avec Proxmox |

Une [GPO](docs/domaine-ad-dhcp-gpo.md) déploie l'agent [GLPI](docs/glpi-nfs.md) sur les postes : l'inventaire du poste PAPA remonte dans srv-docker. Deux rôles [Ansible](docs/ansible.md) pour Windows (supervision et création de VM Hyper-V) ont été écrits et vérifiés (`ansible-lint`, 0 erreur) mais pas lancés : ils sont dans [roles/windows_exporter](roles/windows_exporter) et [roles/hyperv_vm](roles/hyperv_vm).

![Volumes du serveur 2](docs/img/synthese/fig5-ilo-raid.png)

*Figure 4. Les volumes du serveur 2 dans l'iLO : système, RAID 5 et RAID 1.*

Détail : [Hyper-V](docs/hyper-v.md), [domaine, DHCP et GPO](docs/domaine-ad-dhcp-gpo.md), [GLPI](docs/glpi-nfs.md).

## 5. Migration depuis VMware

Entre deux hyperviseurs différents, une VM ne peut pas passer sans redémarrer. On a réduit la coupure : [Veeam](docs/veeam.md) copie la VM pendant qu'elle tourne, puis on l'arrête juste le temps de la dernière copie.

![Coupures](docs/img/synthese/coupures.png)

*Figure 5. Coupure de service de chaque VM déplacée. En gris, les déplacements entre deux Proxmox, pour comparaison.*

| Date | VM | Méthode | Coupure |
|---|---|---|---|
| 09/12, 09:54 | srv-debian | [Veeam](docs/veeam.md) : sauvegarde à chaud puis restauration sur Proxmox | 19 min 52 s |
| 09/12, 10:14 | srv-docker (64 Go) | Veeam, même méthode | 7 min 20 s |
| 10/12, 10:15 | srv-win | Veeam [Instant Recovery](docs/migrations-esxi-proxmox.md) : la VM démarre depuis la sauvegarde | environ 5 min 30 s |
| 14/12 | srv-veeam (280 Go) | import intégré à Proxmox, VM éteinte | 28 min 18 s |
| 15/12 | srv-win et srv-veeam | conversion en VHDX et copie vers [Hyper-V](docs/hyper-v.md) | environ 15 min |

Leçons apprises :

- la première migration a coupé près de 20 minutes, dont 10 pour installer le worker Veeam qu'on n'avait pas préparé ; une fois prêt, srv-docker n'a été coupée que 7 min 20 s ;
- l'[Instant Recovery](docs/migrations-esxi-proxmox.md) refusait le stockage ZFS : il a fallu créer un stockage de type répertoire (veeam-ir) ;
- après l'import de srv-veeam, Windows a vu une nouvelle carte réseau et a repris une adresse en DHCP : il a fallu remettre l'adresse à la main.

Détail : [migrations vers Proxmox](docs/migrations-esxi-proxmox.md), [Veeam](docs/veeam.md).

## 6. Autres solutions testées

| Solution | Ce qu'on a mesuré | Pourquoi elle n'est pas retenue |
|---|---|---|
| [XCP-ng](docs/essais-xcpng-incus-pve7.md) 8.3 | installation automatique en 5 min 45 s | fait la même chose que Proxmox, support plus cher |
| Incus | conteneur Debian 13 démarré en 15 s | récent, peu d'outils d'administration |
| [KVM seul](docs/kvm-seul.md) | installé en 168 s, clone en 1,6 s, VM migrée vers Proxmox en 25,9 s | ni [cluster](docs/cluster.md) ni interface web : tout se fait à la main |
| Mise à jour Proxmox 7.4 vers 9.3 | deux étapes, environ 1 h avec les problèmes | pas de saut direct possible : il faut prévoir la mise à jour |

Détail : [essais XCP-ng, Incus, Proxmox 7](docs/essais-xcpng-incus-pve7.md), [KVM seul](docs/kvm-seul.md).

## 7. Comparatif technique

Note de 1 (faible) à 3 (bon), d'après nos tests ; « non testé » quand on n'a pas pu le vérifier.

| Critère | VMware vSphere | Proxmox VE | [Hyper-V](docs/hyper-v.md) | [XCP-ng](docs/essais-xcpng-incus-pve7.md) | [KVM seul](docs/kvm-seul.md) |
|---|:-:|:-:|:-:|:-:|:-:|
| Haute disponibilité | 3 (non testé) | 3 (2 min 59 s mesurées) | 3 (non testé, [cluster](docs/cluster.md) Windows) | 3 (non testé) | 1 |
| Stockage partagé | 3 (vSAN, payant) | 3 ([CEPH](docs/ceph.md) inclus) | 2 (S2D en Datacenter) | 2 (XOSTOR payant) | 1 |
| Sauvegarde | 3 ([Veeam](docs/veeam.md)) | 3 (intégrée) | 3 (Veeam) | 2 | 1 |
| [Migration à chaud](docs/migration-a-chaud.md) | 3 | 3 (11 ms) | 3 (non testé) | 3 (non testé) | 2 (à la main) |
| VM Windows | 3 | 2 (pilotes VirtIO à ajouter) | 3 (pilotes inclus) | 2 | 2 |
| Interface d'administration | 3 | 3 | 2 | 3 | 1 |
| Communauté, documentation | 3 | 3 | 3 | 2 | 3 |

<p align="center"><img src="docs/img/synthese/comparatif-radar.png" alt="Comparatif des hyperviseurs" width="520"></p>

*Figure 6. Notes de chaque hyperviseur sur les sept critères. Rond plein : vérifié par nos tests ; rond vide : non testé. Les lignes sont très légèrement décalées pour que les notes égales restent visibles.*

## 8. Comparatif financier

**Scénario fixe** : 2 serveurs comme les nôtres (2 processeurs de 12 cœurs chacun), 3 ans, 10 VM dont 3 Windows. Prix relevés en décembre 2026 ; dollars convertis au taux de la BCE du 10/12/2026 (1 € = 1,0855 $).

![Coût sur 3 ans](docs/img/synthese/couts-3-ans.png)

*Figure 7. Coût sur 3 ans par solution, en euros.*

| Solution | Hyperviseur sur 3 ans | Windows Server pour les 3 VM Windows | Total |
|---|---|---|---|
| VMware vSphere Foundation partout | 23 878 € (64 cœurs facturés × 135 $ × 3 ans, support inclus) | 3 250 € | **27 128 €** |
| Proxmox VE partout, support Basic | 4 440 € (4 processeurs × 370 € × 3 ans) | 3 250 € | **7 690 €** |
| [XCP-ng](docs/essais-xcpng-incus-pve7.md) partout, Vates Essential | 6 000 € (2 000 € par an) | 3 250 € | **9 250 €** |
| [Hyper-V](docs/hyper-v.md) partout | 1 625 € (licence Standard pour l'hôte du serveur 1) | 3 250 € | **4 875 €** |
| **Proxmox VE (Linux) + Hyper-V (Windows), notre choix** | 2 220 € (support Basic sur le serveur 1) | 3 250 € (Hyper-V inclus) | **5 470 €** |

Ce qui n'est pas dans le tableau, parce que c'est le même pour toutes les solutions : les licences d'accès clients Windows (CAL), le matériel, l'électricité. [Veeam](docs/veeam.md) Community est gratuit jusqu'à 10 machines : notre scénario est à la limite, une 11e VM imposerait une licence payante. La formation n'est pas chiffrée : Proxmox demande d'apprendre une nouvelle interface ; [Hyper-V](docs/hyper-v.md) s'appuie sur des compétences Windows que l'équipe a déjà. Notre migration a demandé environ 3 h 20 de travail et environ 1 h de coupure cumulée pour les quatre VM passées sur Proxmox.

**Conclusion** : passer de VMware à Proxmox VE + Hyper-V économise environ **21 700 € sur 3 ans** pour 2 serveurs, support Proxmox compris. Hyper-V partout coûte un peu moins cher sur le papier (4 875 €), mais il faut alors payer une licence Windows pour un serveur qui ne fait tourner que du Linux, et le stockage réparti (S2D) exige l'édition Datacenter.

**Sources et hypothèses**

- Proxmox VE : [tarifs des abonnements](https://proxmox.com/en/products/proxmox-virtual-environment/pricing), Basic à 370 € par processeur et par an, hors taxes ; Proxmox reste gratuit sans support.
- Windows Server 2025 : [tarifs Microsoft](https://www.microsoft.com/en-us/windows-server/pricing), Standard à 1 176 $ les 16 cœurs, soit 1 764 $ pour 24 cœurs ; une licence Standard couvre 2 VM Windows, il en faut donc 2 pour 3 VM. La Datacenter (6 771 $ les 16 cœurs, VM illimitées) ne devient rentable qu'au-delà d'une douzaine de VM Windows.
- VMware vSphere Foundation : Broadcom ne publie pas de tarif. 135 $ par cœur et par an, 16 cœurs minimum par processeur, d'après [une estimation publique](https://atonementlicensing.com/blog/vmware-vsphere-foundation-pricing/) ; seul un devis donnerait le vrai prix.
- [XCP-ng](docs/essais-xcpng-incus-pve7.md) : [tarifs Vates](https://vates.tech/en/pricing-and-support), formule Essential jusqu'à 3 hôtes.
- Veeam : [édition Community](https://www.veeam.com/products/free/backup-recovery.html), gratuite jusqu'à 10 machines.
- Taux de change : [BCE, cours du 10/12/2026](https://www.bancaditalia.it/compiti/operazioni-cambi/cambio/cambi_rif_20261210).

Les montants sont dans [donnees/couts.csv](donnees/couts.csv).

## 9. Gestion de projet

Chaque tâche avait un responsable ; chaque action a été notée avec son heure dans un [journal](docs/journal.md), puis reprise dans Git. Chacun a fait ses commits en local sur GitHub Desktop ; à la fin, chacun a poussé son travail sur GitHub une seule fois, de son côté (Tao sur la branche main, Alex sur la branche alexandre), puis les deux branches ont été fusionnées. Le journal date les actions ; les commits datent l'écriture des pages, souvent un ou plusieurs jours après (voir [gestion de projet](docs/gestion-de-projet.md)).

![Planning](docs/img/synthese/planning.png)

*Figure 8. Planning jour par jour, d'après les commits de chacun (jours où les pages ont été écrites).*

![Avancement](docs/img/synthese/avancement.png)

*Figure 9. Tâches terminées par partie : 32 sur 34. Deux tâches n'ont pas été faites faute de temps : la copie des sauvegardes hors du serveur et la comparaison KVM / Hyper-V sur srv-win.*

**Temps passé**, d'après le journal. Les durées des 07 au 10/12 ont été notées sur le moment ; les autres sont estimées et marquées comme telles dans le journal.

![Heures par personne](docs/img/synthese/heures-par-personne.png)

*Figure 10. Heures passées par personne. La partie claire est estimée.*

![Heures par thème](docs/img/synthese/heures-par-theme.png)

*Figure 11. Heures passées par thème et par personne.*

Détail : [gestion de projet](docs/gestion-de-projet.md), [journal](docs/journal.md).

## 10. Usage de l'IA

L'énoncé autorise l'IA comme support. Voici ce qu'elle a fait.

**Ce que l'IA a fait**

- **Écrire les rôles [Ansible](docs/ansible.md)**, du serveur 1 comme du serveur 2. Les commits correspondants le disent (« avec l'aide de l'IA »).

- **Mettre nos commits aux formats de la norme que nous nous sommes imposés** : Rédaction "brouillonne" des commits puis passage à l'IA pour avoir des commits ayant toujours le même format.

**Comment nous avons vérifié** : 5 playbooks ont été lancés sur le serveur 1, et un deuxième passage ne change rien ; `ansible-lint` passe sans erreur ; chaque chiffre du rapport vient d'une capture ou d'une mesure notée dans le suivi ; les rôles Windows, jamais lancés, sont présentés comme tels.

## 11. Bilan et remise à blanc

Les quatre VM ont quitté VMware sans perte de données, et les deux hyperviseurs partagent le même réseau et le même domaine. Le [cluster](docs/cluster.md) [CEPH](docs/ceph.md) reste une maquette sur un seul serveur : en entreprise, il faudrait trois serveurs physiques.

| Risque | Conséquence | Ce qu'il faudrait |
|---|---|---|
| [CEPH](docs/ceph.md) testé sur un seul serveur physique | la panne du serveur arrête tout le [cluster de test](docs/cluster.md) | 3 serveurs physiques |
| Windows Server en version d'évaluation | elle expire au bout de 180 jours | acheter 2 licences Standard |
| Sauvegardes sur le même serveur que les VM | une panne emporte aussi les sauvegardes | copie hors du serveur |
| Prix VMware non publié | le coût de VMware est une estimation | demander un devis |
| Compétences | l'équipe connaît mieux VMware et Windows | former à Proxmox, prendre le support |

La remise à blanc des deux serveurs (suppression des volumes RAID, réinitialisation de l'iLO) sera faite et documentée en fin de projet.

## 12. Glossaire

| Terme | Sens |
|---|---|
| Hyperviseur | logiciel qui fait tourner plusieurs machines virtuelles (VM) sur un serveur |
| VM | machine virtuelle : un serveur simulé par l'hyperviseur |
| Cluster | plusieurs serveurs qui travaillent ensemble et se partagent les VM |
| [HA](docs/haute-disponibilite.md) (haute disponibilité) | si un serveur tombe, ses VM redémarrent seules sur un autre |
| Fencing | isoler un serveur en panne pour qu'il ne touche plus aux données |
| [Migration à chaud](docs/migration-a-chaud.md) | déplacer une VM allumée d'un serveur à l'autre, sans l'arrêter |
| [CEPH](docs/ceph.md) | stockage réparti : chaque donnée est copiée sur plusieurs serveurs |
| OSD | un disque géré par CEPH |
| ZFS, RAID | façons de combiner plusieurs disques pour la vitesse ou la sécurité |
| VirtIO | pilotes qui accélèrent les disques et le réseau des VM sous Proxmox |
| [VXLAN](docs/sdn-vxlan.md), SDN | réseaux virtuels qui passent dans un tunnel par-dessus le réseau existant |
| VLAN | découpage d'un réseau physique en plusieurs réseaux séparés |
| iLO | carte de gestion à distance des serveurs HPE |
| AD, DNS, DHCP, [GPO](docs/domaine-ad-dhcp-gpo.md) | annuaire Windows, résolution des noms, attribution des adresses, règles appliquées aux postes |
| [Ansible](docs/ansible.md) | outil qui décrit une installation dans des fichiers pour la refaire automatiquement |
| IOPS | nombre d'opérations disque par seconde |

## 13. Liste des annexes

Serveur 1 (Proxmox, Tao) : [installation](docs/installation-proxmox.md) · [labo DHCP](docs/reseau-labo-dhcp.md) · [cluster](docs/cluster.md) · [CEPH](docs/ceph.md) · [migration à chaud](docs/migration-a-chaud.md) · [haute disponibilité](docs/haute-disponibilite.md) · [heure](docs/ntp.md) · [sauvegarde](docs/sauvegarde.md) · [supervision](docs/supervision.md) · [KVM seul](docs/kvm-seul.md) · [fio](docs/performances-fio.md) · [modèles](docs/modeles-cloud-init-packer.md) · [SDN](docs/sdn-vxlan.md) · [pve-n4](docs/pve-n4.md) · [serveur mail](docs/serveur-mail-pki.md) · [Isomesh](docs/isomesh.md) · [LibreNMS](docs/librenms.md) · [Ansible](docs/ansible.md)

Serveur 2 (ESXi puis Hyper-V, Alex) : [ESXi et vCenter](docs/esxi-vcenter.md) · [GLPI et NFS](docs/glpi-nfs.md) · [Veeam](docs/veeam.md) · [migrations](docs/migrations-esxi-proxmox.md) · [essais XCP-ng, Incus](docs/essais-xcpng-incus-pve7.md) · [Hyper-V](docs/hyper-v.md) · [domaine](docs/domaine-ad-dhcp-gpo.md) · [pare-feu OPNsense](docs/pare-feu-opnsense.md)

Projet : [gestion de projet](docs/gestion-de-projet.md) · [journal](docs/journal.md) · [données](donnees) · [scripts des graphiques](scripts)
