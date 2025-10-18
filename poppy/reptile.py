import requests
response = requests.get("https://wenshu.court.gov.cn/website/wenshu/181029CR4M5A62CH/index.html")
if response.ok:
    print(response.text)
else:
    print("请求失败")
# if response.status_code >= 200 and response.status_code < 400:
#     ...#获取响应体内容
# elif response.status_code >= 400 and response.status_code <500:
#     print("请求失败，客户端错误")
# elif response.status_code >= 500:
#     print("请求失败，服务器错误")