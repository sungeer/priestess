def get_weather(location: str) -> str:
    """返回指定城市的天气，示例实现
    """
    weather = {
        'Hangzhou': '24℃',
        'Beijing': '18℃',
    }
    city = location.split(',')[0].strip()
    return weather.get(city, 'unknown')
