from diagrams.custom import Custom
import os

# Caminho base absoluto para os ícones
ICON_BASE = os.path.join(os.path.dirname(__file__), "..", "icons")
APPLICATIONS_PATH = os.path.join(ICON_BASE, "applications")


def applications_database(label="Database"):
    return Custom(label, os.path.join(APPLICATIONS_PATH, "database.png"))
