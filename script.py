import requests

def get_public_ip():
    url = "https://ifconfig.me/ip"
    return requests.get(url, timeout=5).text.strip()

def get_geo_info(ip):
    url = f"http://ip-api.com/json/{ip}"
    return requests.get(url, timeout=5).json()

def main():
    try:
        ip = get_public_ip()
        geo = get_geo_info(ip)

        if geo["status"] != "success":
            print("❌ 无法获取地理位置")
            return

        print("=" * 40)
        print("🌐 Public IP Info")
        print("=" * 40)
        print(f"IP Address : {ip}")
        print(f"Country    : {geo.get('country', '-')}")
        print(f"Region     : {geo.get('regionName', '-')}")
        print(f"City       : {geo.get('city', '-')}")
        print(f"ISP        : {geo.get('isp', '-')}")
        print(f"Timezone   : {geo.get('timezone', '-')}")
        print("=" * 40)

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()