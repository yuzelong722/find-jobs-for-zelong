"""为 30 家公司添加 domain 字段（用于拉取 favicon logo）"""
import json
import re
from pathlib import Path

DATA_FILE = Path('/Users/yuzelong/WorkBuddy/2026-05-14-task-4/秋招作战中心/data.js')

# 公司 → 域名映射（用于 Google favicon API）
domain_map = {
    "字节跳动": "bytedance.com",
    "腾讯": "tencent.com",
    "阿里巴巴": "alibaba.com",
    "百度": "baidu.com",
    "快手": "kuaishou.com",
    "美团": "meituan.com",
    "DeepSeek": "deepseek.com",
    "智谱 AI": "zhipuai.cn",
    "MiniMax": "minimax.io",
    "月之暗面 Kimi": "moonshot.cn",
    "腾讯企点": "qidian.qq.com",
    "网易七鱼": "163.com",
    "阿里钉钉": "dingtalk.com",
    "飞书": "feishu.cn",
    "用友金蝶": "yonyou.com",
    "Salesforce 中国": "salesforce.com",
    "明源云": "mysoft.com.cn",
    "广联达": "glodon.com",
    "小红书": "xiaohongshu.com",
    "B 站": "bilibili.com",
    "剪映/CapCut": "capcut.com",
    "可灵 (快手)": "klingai.com",
    "网易有道": "youdao.com",
    "美图秀秀": "meitu.com",
    "浙江省定向选调": "zj.gov.cn",
    "央国企（建筑）": "cscec.com",
    "国考（外交/商务）": "fmprc.gov.cn",
    "Mem0/Letta 类创业": "mem0.ai",
    "面壁/阶跃星辰": "modelbest.cn",
    "Manus/Pokee 类": "manus.im",
}

text = DATA_FILE.read_text(encoding='utf-8')

# 解析 JSON
m = re.match(r'^window\.PRESET_DATA = (.*);\s*$', text, re.DOTALL)
if not m:
    raise SystemExit('Failed to parse data.js')

data = json.loads(m.group(1))

# 添加 domain
matched = 0
for c in data['companies']:
    name = c['name']
    c['domain'] = domain_map.get(name, '')
    if c['domain']:
        matched += 1
    if 'dept' not in c:
        c['dept'] = ''

print(f'Matched domains: {matched}/{len(data["companies"])}')

# 写回
DATA_FILE.write_text(
    'window.PRESET_DATA = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n',
    encoding='utf-8'
)
print('Updated:', DATA_FILE)
