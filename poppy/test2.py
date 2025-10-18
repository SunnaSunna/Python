from bs4 import BeautifulSoup
import requests
headers ={#跨过只能进行浏览器访问的权限
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"
}
response = requests.get("https://wenshu.court.gov.cn/website/wenshu/181217BMTKHNT2W0/index.html?pageId=8c812d63b62169c123158d1dac567eef&s14=321&s16=%E9%9D%9E%E6%B3%95%E7%A7%8D%E6%A4%8D%E6%AF%92%E5%93%81%E5%8E%9F%E6%A4%8D%E7%89%A9%E7%BD%AA",headers=headers)
print(response.status_code)
contents = response.content
soup = BeautifulSoup(contents,"html.parser")
all_province=soup.find_all("a",attrs={"class":"jstree-anchor",
                                      "href":"#","tabindex":"-1"})
for province in all_province:
    print(province)
