import requests

def check_nitro_code(code):
    url = f"https://discord.com/api/v9/entitlements/gift-codes/{code}?with_application=false&with_subscription_plan=true"
    headers = {
        "Authorization": "YOUR_DISCORD_TOKEN_HERE"
    }
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return True, "Le code Nitro est valide."
    elif response.status_code == 404:
        return False, "Le code Nitro est invalide."
    else:
        return False, f"Erreur lors de la vérification du code : {response.status_code}"

if __name__ == "__main__":
    nitro_code = input("Entrez le code Nitro : ")
    is_valid, message = check_nitro_code(nitro_code)
    print(message)