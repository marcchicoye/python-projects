import requests
from bs4 import BeautifulSoup

def print_secret_message(url: str) -> None:
    table = extract_html_table_from_url_page(url)
    result = create_dict_of_coordinate_from_html_table(table)
    print(create_string_from_dict_of_coordinate(result))


def extract_html_table_from_url_page(url: str):
    response = ""

    try:
        response = requests.get(url)

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.Timeout:
        print("The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")

    html = response.text
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")
    return table


def create_dict_of_coordinate_from_html_table(html_table: str) -> dict:
    X_COORDINATE_POSITION = 0
    Y_COORDINATE_POSITION = 2
    CHARACTER_POSITION = 1
    result = {}
    for row in html_table.find_all("tr"):
        x = ""
        character = ""
        y = ""
        is_extracted = False
        for i, cell in enumerate(row.find_all("td")):
            try:
                if i == X_COORDINATE_POSITION:
                    x = int(cell.get_text(strip=True))
                if i == CHARACTER_POSITION:
                    character = cell.get_text(strip=True)
                if i == Y_COORDINATE_POSITION:
                    y = int(cell.get_text(strip=True))
                is_extracted = True
            except(ValueError, TypeError):
                break
        if is_extracted:
            result[(x,y)] = character
    return result


def create_string_from_dict_of_coordinate(coordinate: dict) -> str:
    INITIALIZATION = -1
    tri = sorted(coordinate.items(), key=lambda item: (-item[0][1], item[0][0]))
    index_y = INITIALIZATION
    secret = ""
    index_x = INITIALIZATION
    for i, grid in enumerate(tri):
        x = grid[0][0]
        y = grid[0][1]
        character = grid[1]

        if i == 0:
            index_y = y
            index_x = 0

        if y != index_y:
            index_y = y
            secret = secret + '\n'
            index_x = 0

        while x > index_x:
            secret = secret + ' '
            index_x += 1

        secret = secret + character
        index_x += 1
    return secret


if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"
    url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
    print_secret_message(url)