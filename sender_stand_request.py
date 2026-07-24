import requests
import configuration
import data


def create_user():
    account = requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                  headers=data.Header,
                  json = data.Body_user)
    return account

def create_kit(token, name):
    header_kit = data.Header.copy()
    header_kit['Authorization'] = 'Bearer ' + token
    body = data.Body_kits.copy()
    body['name'] = name

    account = requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                            headers=header_kit,
                            json= body)
    return account