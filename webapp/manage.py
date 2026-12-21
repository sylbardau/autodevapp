#!/usr/bin/env python
"""Utilitaire de ligne de commande pour l'administration de Django."""
import os
import sys
 
 
def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "dockngo.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Impossible d'importer Django. Vérifiez qu'il est installé et "
            "que l'environnement virtuel est activé."
        ) from exc
    execute_from_command_line(sys.argv)
 
 
if __name__ == "__main__":
    main()
 