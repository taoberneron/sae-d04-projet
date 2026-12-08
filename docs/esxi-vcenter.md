# ESXi et vCenter sur le serveur 2

*Auteur : Alex*

[Retour au rapport](../RAPPORT.md)

## Ce qu'on a fait

### 1. Installer l'ESXi 8.0.1

L'installation se fait à distance, par la console de l'iLO du serveur 2.

![esxi-choix-disque](img/serveur2/esxi-choix-disque.png)

L'installeur de l'ESXi 8.0.1 (2) ouvert dans la console de l'iLO. Le cadre 1 est le disque choisi pour le système. Les autres disques gardent les VM.

### 2. Lui donner son adresse

Dans l'écran de l'ESXi, on fixe le nom et l'adresse de gestion. On active aussi le SSH.

![esxi-dcui-reseau](img/serveur2/esxi-dcui-reseau.png)

Dans le menu de gestion de l'ESXi (2), le cadre 1 montre le nom esxi-alex et l'adresse fixe 10.202.67.2.
