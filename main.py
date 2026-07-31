import os

import qrcode

# 1. 提示用户在终端输入想要转换的链接
url = input("🔗 请输入你要转换成二维码的链接 (URL): ").strip()

# 简单检查一下用户是不是什么都没输就按了回车
if not url:
    print("❌ 输入不能为空，程序已退出。")
    exit()

# 2. 生成 QR code
img = qrcode.make(url)

# 3. 获取当前代码文件所在的路径，确保图片保存在同一个地方
current_dir = os.path.dirname(os.path.abspath(__file__))
output_file = os.path.join(current_dir, "my_qrcode.png")

# 4. 存图片
with open(output_file, "wb") as f:
    img.save(f)

# 打印结果
print("✅ QR Code 生成成功！")
print(f"📁 图片已保存在: {output_file}")
