import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def get_post(post_id):
    resp = requests.get(f"{BASE_URL}/{post_id}")
    return resp.json()

if __name__ == '__main__':
    data = get_post(1)
    print(data['title'])
