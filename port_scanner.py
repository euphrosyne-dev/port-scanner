"""
Scanner de Ports TCP en Python - Projet Personnel Cybersécurité
Auteur: Nathan Lemaitre
Objectif: Déterminer quels ports sont ouverts sur une adresse IP cible.
Ce script utilise la librairie 'socket' standard de Python pour la connexion.
"""

import socket
import sys
from datetime import datetime


def run_scan():
    target_host = input(
        "Entrez l'adresse IP ou le nom d'hôte cible à scanner (ex: 127.0.0.1 ou localhost): "
    )

    start_port = 20
    end_port = 100

    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(
            f"\n[Erreur] Hôte introuvable : {target_host}. Veuillez vérifier l'adresse."
        )
        sys.exit()

    print("-" * 60)
    print(f"Scanning des ports de l'hôte: {target_host} ({target_ip})")
    print(f"Plage de ports: {start_port} à {end_port}")
    t1 = datetime.now()
    print("-" * 60)

    open_ports_count = 0

    try:
        for port in range(start_port, end_port + 1):

            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            s.settimeout(0.5)

            result = s.connect_ex((target_ip, port))

            if result == 0:
                print(f"[+] Port {port:<5} est OUVERT")
                open_ports_count += 1

            s.close()

    except KeyboardInterrupt:
        print("\nScan interrompu par l'utilisateur.")
        sys.exit()

    except socket.error as e:
        print(
            f"\n[Erreur] Erreur de socket : {e}. Impossible de se connecter à l'hôte."
        )
        sys.exit()

    t2 = datetime.now()
    total_time = t2 - t1
    print("-" * 60)
    print(f"Scan terminé. {open_ports_count} ports ouverts trouvés.")
    print(f"Temps d'exécution : {total_time}")
    print("-" * 60)


if __name__ == "__main__":
    run_scan()
