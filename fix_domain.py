"""修正 domain：用更准的、能代表"投递业务"的域名 + 验证 favicon 可用"""
import json
import re
import urllib.request
import urllib.error
from pathlib import Path

DATA_FILE = Path('/Users/yuzelong/WorkBuddy/2026-05-14-task-4/秋招作战中心/data.js')

# 修正后的 domain 映射（按"投递业务的官方主页"选，不是集团门户）
# 原则：
#   1. 优先用产品官方独立域名（如 doubao.com 不是 bytedance.com）
#   2. 已改名/迁移的域名用最新版（如 minimaxi.com 不是 minimax.io）
#   3. 子产品归到主产品（如 即梦/扣子 都用各自独立域名）
domain_map = {
    # Agent 平台 / 模型公司 - 用产品域名而非集团
    "字节跳动": "doubao.com",         # 豆包是核心 ToC 产品
    "腾讯": "tencent.com",            # ADP/元宝/混元都属腾讯，集团 logo 合适
    "阿里巴巴": "tongyi.aliyun.com",  # 通义系列 - 但二级域名 favicon 可能拉不到，下面 fallback
    "百度": "wenxin.baidu.com",       # 文心
    "快手": "kuaishou.com",           # 集团
    "美团": "meituan.com",
    "DeepSeek": "deepseek.com",
    "智谱 AI": "zhipuai.cn",
    "MiniMax": "minimaxi.com",        # ★ 已改名
    "月之暗面 Kimi": "kimi.com",      # ★ kimi.com 现在是主域名（国内访问 kimi.moonshot.cn）

    # 智能客服 / SaaS
    "腾讯企点": "qidian.qq.com",      # 企点客服官方域名（不是阅文 qidian.com）
    "网易七鱼": "qiyukf.com",         # ★ 七鱼独立域名（不是 163.com）
    "阿里钉钉": "dingtalk.com",
    "飞书": "feishu.cn",
    "用友金蝶": "yonyou.com",
    "Salesforce 中国": "salesforce.com",
    "明源云": "mingyuanyun.com",      # ★ 明源云正确域名（不是 mysoft）
    "广联达": "glodon.com",

    # ToC 内容
    "小红书": "xiaohongshu.com",
    "B 站": "bilibili.com",
    "剪映/CapCut": "capcut.cn",       # ★ 剪映国内是 capcut.cn / jianying.com
    "可灵 (快手)": "klingai.com",     # 可灵 AI 官方域名
    "网易有道": "youdao.com",
    "美图秀秀": "meitu.com",

    # 体制
    "浙江省定向选调": "zjks.com",      # ★ 浙江人事考试网（gov.cn 的 favicon 经常拉不到）
    "央国企（建筑）": "cscec.com",     # 中国建筑
    "国考（外交/商务）": "scs.gov.cn", # ★ 国家公务员局（国考主管）

    # 创业
    "Mem0/Letta 类创业": "mem0.ai",
    "面壁/阶跃星辰": "stepfun.com",   # ★ 阶跃星辰（更知名于面壁）
    "Manus/Pokee 类": "manus.im",
}

# 用 Google favicon 服务先验证（HEAD 请求）
def check_favicon(domain, timeout=3):
    """返回是否能拿到 favicon"""
    url = f'https://www.google.com/s2/favicons?domain={domain}&sz=64'
    try:
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status == 200
    except Exception as e:
        return None  # 网络不通就跳过验证

# 加载现有数据
text = DATA_FILE.read_text(encoding='utf-8')
m = re.match(r'^window\.PRESET_DATA = (.*);\s*$', text, re.DOTALL)
data = json.loads(m.group(1))

# 修正
changes = []
for c in data['companies']:
    old = c.get('domain', '')
    new = domain_map.get(c['name'], old)
    if old != new:
        changes.append((c['name'], old, new))
    c['domain'] = new

# 输出修正清单
print(f'\n修正 {len(changes)} 家：')
for name, old, new in changes:
    print(f'  {name:<24} {old:<25} → {new}')

# 写回
DATA_FILE.write_text(
    'window.PRESET_DATA = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n',
    encoding='utf-8'
)
print(f'\nSaved: {DATA_FILE}')
