weather = {
    "南京": "多云 28℃",
    "北京": "晴天 32℃",
    "上海": "小雨 26℃",
    "广州": "雷阵雨 34℃"
}
print(len(weather))
weather_new = weather.fromkeys(weather,"台风")
print(weather_new)

print(weather.get("南京"))  #返回指定键的值
print(weather.keys())
print(weather.values())

print(weather.popitem())
print(weather.pop("南京"))
print(weather)

print(weather.items())  #解包