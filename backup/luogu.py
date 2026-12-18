import base64
import random
import time
import requests
from tqdm import tqdm
from tenacity import retry, stop_after_attempt, wait_exponential

# ================= 配置区 =================
# 你的 VJudge Cookie (必须填，否则无法提交)
COOKIES = {
    'JSESSIONID': '你的_JSESSIONID_值',
}

HEADERS = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "x-requested-with": "XMLHttpRequest"
}

# 提交参数配置
LANGUAGE_ID = 3       # C++11 (1:C, 2:C++, 3:C++11, 4:C++14, 5:C++17, 6:Java, 7:Python3)
JUDGE_NAME = "Archive" # 提交方式：归档 (如果抓包发现是其他名字，请修改)
SOURCE_CODE = base64.b64encode(b"// archive").decode() # Base64 编码的任意代码
# ==========================================

@retry(stop=stop_after_attempt(5), wait=wait_exponential(multiplier=1, min=2, max=10))
def fetch_problem_list(start: int, length: int = 100) -> dict:
    """获取 VJudge 洛谷题目列表"""
    time.sleep(random.uniform(1.0, 2.0))
    url = "https://vjudge.net/problem/list"
    params = {"OJ": "Luogu", "start": start, "length": length}
    resp = requests.get(url, params=params, headers=HEADERS, cookies=COOKIES, timeout=15)
    resp.raise_for_status()
    return resp.json()

def get_all_luogu_ids() -> list:
    """获取所有洛谷题目的 VJudge 内部 ID"""
    print("正在获取 VJudge 上的洛谷题目列表...")
    all_ids = []
    start = 0
    length = 100
    
    with tqdm(desc="拉取题目列表") as pbar:
        while True:
            data = fetch_problem_list(start, length)
            records = data.get("data", [])
            if not records:
                break
            
            for record in records:
                all_ids.append(record["id"])
            
            pbar.update(len(records))
            if len(records) < length:
                break
            start += length
            
    print(f"✅ 共找到 {len(all_ids)} 道洛谷题目。")
    return all_ids

@retry(stop=stop_after_attempt(5), wait=wait_exponential(multiplier=1, min=2, max=10))
def submit_archive(problem_id: int) -> bool:
    """向 VJudge 提交归档请求"""
    url = "https://vjudge.net/solution/save"
    payload = {
        "problemId": problem_id,
        "language": LANGUAGE_ID,
        "source": SOURCE_CODE,
        "judge": JUDGE_NAME
    }
    resp = requests.post(url, data=payload, headers=HEADERS, cookies=COOKIES, timeout=15)
    resp.raise_for_status()
    return resp.status_code == 200

def main():
    if COOKIES['JSESSIONID'] == '你的_JSESSIONID_值':
        print("❌ 请先在代码顶部填写你的 JSESSIONID！")
        return

    ids = get_all_luogu_ids()
    if not ids:
        print("⚠️ 未找到任何洛谷题目。")
        return

    print(f"开始批量归档 {len(ids)} 道题目...")
    success_count = 0
    
    with tqdm(total=len(ids), desc="批量归档") as pbar:
        for pid in ids:
            try:
                submit_archive(pid)
                success_count += 1
            except Exception as e:
                print(f"\n❌ 题目 {pid} 归档失败: {e}")
            
            # 礼貌延迟，防止被 VJudge 封禁
            time.sleep(random.uniform(1.5, 3.0))
            pbar.update(1)

    print(f"\n✅ 归档完成！成功提交 {success_count}/{len(ids)} 道题目。")

if __name__ == "__main__":
    main()