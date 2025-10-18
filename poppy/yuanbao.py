from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from bs4 import BeautifulSoup
import time
import re
import json
import os


def auto_crawl_province_cases():
    """
    使用Microsoft Edge自动爬取各省份非法种植毒品原植物案件数量
    """
    # 配置Edge浏览器选项
    edge_options = Options()
    edge_options.add_argument('--headless')  # 无头模式，不显示浏览器窗口
    edge_options.add_argument('--no-sandbox')
    edge_options.add_argument('--disable-dev-shm-usage')
    edge_options.add_argument('--disable-gpu')
    edge_options.add_argument(
        '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Edge/91.0.864.59')
    edge_options.add_argument('--window-size=1920,1080')
    edge_options.add_argument('--disable-blink-features=AutomationControlled')
    edge_options.add_experimental_option('excludeSwitches', ['enable-automation'])
    edge_options.add_experimental_option('useAutomationExtension', False)

    driver = None
    province_data = {}

    try:
        print("启动Microsoft Edge浏览器...")

        # 自动查找EdgeDriver路径（Windows系统）
        edge_driver_path = None
        possible_paths = [
            "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedgedriver.exe",
            "C:\\Program Files\\Microsoft\\Edge\\Application\\msedgedriver.exe",
            os.path.join(os.environ.get('PROGRAMFILES', ''), "Microsoft", "Edge", "Application", "msedgedriver.exe"),
            os.path.join(os.environ.get('PROGRAMFILES(X86)', ''), "Microsoft", "Edge", "Application",
                         "msedgedriver.exe")
        ]

        for path in possible_paths:
            if os.path.exists(path):
                edge_driver_path = path
                break

        if not edge_driver_path:
            # 如果找不到，尝试使用系统PATH中的msedgedriver
            edge_driver_path = "msedgedriver"

        # 创建Edge服务
        service = Service(executable_path=edge_driver_path)

        # 初始化Edge浏览器
        driver = webdriver.Edge(service=service, options=edge_options)

        # 隐藏WebDriver特征
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        # 访问裁判文书网搜索页面
        print("访问裁判文书网...")
        driver.get("https://wenshu.court.gov.cn/website/wenshu/181217BMTKHNT2W0/index.html")
        time.sleep(3)

        # 输入搜索关键词
        print("输入搜索关键词: 非法种植毒品原植物")
        search_input = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input.searchKey.search-inp"))
        )
        search_input.clear()
        search_input.send_keys("非法种植毒品原植物")

        # 点击搜索按钮
        print("点击搜索按钮...")
        search_button = driver.find_element(By.CSS_SELECTOR, "div.search-rightBtn")
        search_button.click()

        # 等待搜索结果加载
        print("等待搜索结果加载...")
        time.sleep(8)

        # 获取页面源码进行分析
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')

        print("分析页面结构，查找省份数据...")

        # 方法1: 查找树形菜单中的省份数据
        tree_elements = soup.find_all(class_=re.compile(r'jstree|tree|node'))
        for element in tree_elements:
            text = element.get_text(strip=True)
            if text:
                # 匹配省份名称和数字
                province_match = re.search(
                    r'(北京|天津|河北|山西|内蒙古|辽宁|吉林|黑龙江|上海|江苏|浙江|安徽|福建|江西|山东|河南|湖北|湖南|广东|广西|海南|重庆|四川|贵州|云南|西藏|陕西|甘肃|青海|宁夏|新疆)',
                    text)
                if province_match:
                    province = province_match.group(1)
                    # 提取数字
                    numbers = re.findall(r'\((\d+)\)|（(\d+)）|\[(\d+)\]|【(\d+)】|\s(\d+)\s', text)
                    if numbers:
                        count = next((num for tuple in numbers for num in tuple if num), '0')
                        province_data[province] = int(count)
                        print(f"找到: {province} - {count}件")

        # 方法2: 查找所有可能包含省份数据的元素
        if not province_data:
            print("方法1未找到数据，尝试方法2...")
            all_elements = soup.find_all(['div', 'span', 'li', 'a', 'p'])
            for element in all_elements:
                text = element.get_text(strip=True)
                if text and len(text) < 100:
                    # 检查是否包含省份和数字
                    match = re.search(
                        r'(北京|天津|河北|山西|内蒙古|辽宁|吉林|黑龙江|上海|江苏|浙江|安徽|福建|江西|山东|河南|湖北|湖南|广东|广西|海南|重庆|四川|贵州|云南|西藏|陕西|甘肃|青海|宁夏|新疆).*?(\d+)',
                        text)
                    if match:
                        province = match.group(1)
                        count = match.group(2)
                        province_data[province] = int(count)
                        print(f"找到: {province} - {count}件")

        # 方法3: 查找统计信息区域
        if not province_data:
            print("方法2未找到数据，尝试方法3...")
            statistical_elements = soup.find_all(class_=re.compile(r'count|total|number|stat|data'))
            for element in statistical_elements:
                text = element.get_text(strip=True)
                if text:
                    # 尝试提取省份和数量信息
                    lines = text.split('\n')
                    for line in lines:
                        line = line.strip()
                        match = re.search(
                            r'(北京|天津|河北|山西|内蒙古|辽宁|吉林|黑龙江|上海|江苏|浙江|安徽|福建|江西|山东|河南|湖北|湖南|广东|广西|海南|重庆|四川|贵州|云南|西藏|陕西|甘肃|青海|宁夏|新疆).*?[:：]?\s*(\d+)',
                            line)
                        if match:
                            province = match.group(1)
                            count = match.group(2)
                            province_data[province] = int(count)
                            print(f"找到: {province} - {count}件")

        # 如果仍然没有找到数据，尝试点击展开所有树节点
        if not province_data:
            print("方法3未找到数据，尝试展开树形菜单...")
            try:
                # 查找所有可点击的树节点
                clickable_elements = driver.find_elements(By.CSS_SELECTOR,
                                                          ".jstree-closed, .tree-node, [aria-expanded='false']")
                for i, element in enumerate(clickable_elements[:15]):  # 只尝试前15个
                    try:
                        print(f"尝试展开第 {i + 1} 个节点...")
                        element.click()
                        time.sleep(1)
                    except Exception as e:
                        print(f"展开节点失败: {e}")
                        continue

                # 重新获取页面源码
                time.sleep(3)
                page_source = driver.page_source
                soup = BeautifulSoup(page_source, 'html.parser')

                # 再次尝试查找数据
                expanded_elements = soup.find_all(class_=re.compile(r'jstree|tree'))
                for element in expanded_elements:
                    text = element.get_text(strip=True)
                    if text:
                        match = re.search(
                            r'(北京|天津|河北|山西|内蒙古|辽宁|吉林|黑龙江|上海|江苏|浙江|安徽|福建|江西|山东|河南|湖北|湖南|广东|广西|海南|重庆|四川|贵州|云南|西藏|陕西|甘肃|青海|宁夏|新疆).*?(\d+)',
                            text)
                        if match:
                            province = match.group(1)
                            count = match.group(2)
                            province_data[province] = int(count)
                            print(f"找到: {province} - {count}件")

            except Exception as e:
                print(f"展开树节点时出错: {e}")

        # 保存页面源码用于调试
        with open('edge_crawl_result.html', 'w', encoding='utf-8') as f:
            f.write(driver.page_source)
        print("页面源码已保存到 edge_crawl_result.html")

        return province_data

    except Exception as e:
        print(f"自动爬取过程中出错: {e}")
        # 保存错误时的页面源码
        if driver:
            with open('edge_error_page.html', 'w', encoding='utf-8') as f:
                f.write(driver.page_source)
            print("错误页面已保存到 edge_error_page.html")
        return {}
    finally:
        if driver:
            driver.quit()


def save_results(province_data):
    """保存爬取结果"""
    if province_data:
        # 按案件数量排序
        sorted_data = dict(sorted(province_data.items(), key=lambda x: x[1], reverse=True))

        print("\n" + "=" * 60)
        print("各省份非法种植毒品原植物案件数量统计")
        print("=" * 60)

        total_cases = 0
        for province, count in sorted_data.items():
            print(f"{province}: {count} 件")
            total_cases += count

        print("-" * 30)
        print(f"总计: {total_cases} 件")

        # 保存到JSON文件
        with open('edge_province_case_results.json', 'w', encoding='utf-8') as f:
            json.dump(sorted_data, f, ensure_ascii=False, indent=2)
        print("\n结果已保存到 edge_province_case_results.json")

    else:
        print("未找到任何省份数据")


def check_edge_driver_installation():
    """检查EdgeDriver安装情况"""
    print("检查Microsoft Edge Driver安装情况...")

    # 检查常见安装路径
    possible_paths = [
        "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedgedriver.exe",
        "C:\\Program Files\\Microsoft\\Edge\\Application\\msedgedriver.exe",
        os.path.join(os.environ.get('PROGRAMFILES', ''), "Microsoft", "Edge", "Application", "msedgedriver.exe"),
        os.path.join(os.environ.get('PROGRAMFILES(X86)', ''), "Microsoft", "Edge", "Application", "msedgedriver.exe")
    ]

    found = False
    for path in possible_paths:
        if os.path.exists(path):
            print(f"找到EdgeDriver: {path}")
            found = True
            break

    if not found:
        print("未找到EdgeDriver，请确保已安装Microsoft Edge WebDriver")
        print("下载地址: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/")
        print("请下载与您Edge浏览器版本匹配的WebDriver")


if __name__ == "__main__":
    print("开始使用Microsoft Edge自动爬取裁判文书网各省份案件数量...")
    print("=" * 60)

    # 检查EdgeDriver安装
    check_edge_driver_installation()

    # 执行自动爬取
    results = auto_crawl_province_cases()

    # 保存并显示结果
    save_results(results)

    print("=" * 60)
    print("爬取完成！")