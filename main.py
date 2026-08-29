import os

# Notion API Configuration
NOTION_TOKEN = os.getenv("NOTION_TOKEN", "TU_TOKEN_AQUI")

def main():
    print("Backend Notion iniciado correctamente")

if __name__ == "__main__":
    main()
