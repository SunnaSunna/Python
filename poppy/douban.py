import requests
headers ={
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"
}
response = requests.get("https://movie.douban.com/top250",headers=headers)
print(response.status_code)#状态码是418，可以通过定义请求头
print(response.text)
