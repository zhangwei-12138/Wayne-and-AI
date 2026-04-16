import subprocess
import re

def ping_host(host, count=3):
    try:
        # Mac 系统 ping 命令：-c 次数
        result = subprocess.run(
            ["ping", "-c", str(count), host],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding="utf-8"
        )
        output = result.stdout

        # 匹配 avg/平均 时间（Mac ping 输出格式）
        avg_match = re.search(r"avg\/([\d\.]+)\/", output)
        if avg_match:
            avg = float(avg_match.group(1))
            return avg, "在线"
        else:
            return None, "超时"
    except:
        return None, "异常"

if __name__ == "__main__":
    targets = {
        "GitHub": "github.com",
        "Google": "https://www.google.com/search?q=google.com",
        "Yahoo Japan": "yahoo.co.jp",
        "HSBC HK": "www.hsbc.com.hk"
    }

    print(f"{'目标名称':<12} | {'延迟 (ms)':<10} | {'状态':<6}")
    print("-" * 40)

    for name, host in targets.items():
        # 清理 URL 格式，只保留域名
        host = host.replace("https://", "").replace("http://", "").split("/")[0]
        avg, status = ping_host(host, 3)
        delay = f"{avg:.1f}" if avg else "—"
        print(f"{name:<12} | {delay:<10} | {status:<6}")