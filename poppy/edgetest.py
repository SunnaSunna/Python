import os


def check_driver():
    # 检查系统PATH中的驱动
    paths = os.environ['PATH'].split(';')
    edge_drivers = [p for p in paths if 'msedgedriver.exe' in os.listdir(p) if os.path.exists(p)]

    if edge_drivers:
        print("找到EdgeDriver在以下位置:")
        for path in edge_drivers:
            print(f"- {path}\\msedgedriver.exe")
    else:
        print("未在PATH中找到EdgeDriver")


check_driver()