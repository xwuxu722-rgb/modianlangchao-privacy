from pathlib import Path

ROOT = Path("/storage/emulated/0/Documents/墨点浪潮")
ROOT.mkdir(parents=True, exist_ok=True)

html = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>墨点浪潮 隐私政策</title>
<style>
body{margin:0;background:#f3efe6;color:#1c1c1e;font-family:"KaiTi","楷体",serif;line-height:1.8}
main{max-width:820px;margin:0 auto;padding:24px 18px 48px}
h1{font-size:26px;text-align:center;margin:10px 0 4px}
h2{font-size:19px;border-left:4px solid #b82f26;padding-left:10px;margin-top:26px}
p{margin:8px 0;font-size:16px}
.note{color:#555;font-size:14px;text-align:center}
.box{background:#fffaf0;border:1px solid #d8cfbe;border-radius:12px;padding:14px 16px;margin-top:18px}
footer{margin-top:30px;color:#666;font-size:14px;text-align:center}
</style>
</head>
<body>
<main>
<h1>墨点浪潮 隐私政策</h1>
<p class="note">生效日期：2026年12月20日　开发者：许久工作室</p>
<div class="box"><p>欢迎体验《墨点浪潮》。我们重视您的隐私，并致力于保护您的个人信息。</p></div>
<h2>一、信息收集与使用</h2>
<p>1. 当前版本为单机离线游戏，不收集姓名、手机号、邮箱、位置、通讯录、相册等个人信息。</p>
<p>2. 当前版本不申请网络、相机、麦克风、存储读写等权限，仅使用震动权限用于技能与受击反馈。</p>
<h2>二、本地存储数据</h2>
<p>1. 墨点、角色升级、存档槽、设置与续玩进度仅保存在设备本地应用私有目录，不上传服务器。</p>
<p>2. 卸载游戏或清除应用数据即可删除本地记录。</p>
<h2>三、第三方服务与SDK</h2>
<p>当前版本未接入第三方广告、统计、支付或生成式AI服务SDK。后续如接入将更新本政策并另行征得同意。</p>
<h2>四、未成年人保护</h2>
<p>本游戏无充值、无社交聊天、无联网交互，建议未成年人在监护人指导下合理安排游戏时间。</p>
<h2>五、用户权利</h2>
<p>无需注册账号。如需删除数据，可在系统设置中清除应用数据或直接卸载本应用。</p>
<h2>六、联系我们</h2>
<p>如对本政策有疑问，可通过 TapTap 开发者主页联系许久工作室。</p>
<h2>七、政策更新</h2>
<p>如游戏功能或政策变化，我们会更新本页内容并自公布之日起生效。</p>
<footer>
<p>健康游戏忠告：抵制不良游戏，拒绝盗版游戏。注意自我保护，谨防受骗上当。适度游戏益脑，沉迷游戏伤身。合理安排时间，享受健康生活。</p>
<p>© 2026 许久工作室 · 墨点浪潮</p>
</footer>
</main>
</body>
</html>"""

tmp = (ROOT / "index.html").with_suffix(".tmp")
tmp.write_text(html, encoding="utf-8", newline="\n")
tmp.replace(ROOT / "index.html")
print("已重新生成干净 index.html")