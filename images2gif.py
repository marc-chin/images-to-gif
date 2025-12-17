from PIL import Image
import os

#test

def images_to_gif_pillow(
    img_dir: str,          # 图片文件夹路径
    output_gif: str,       # 输出GIF路径（如"output.gif"）
    fps: int = 5,          # 帧率（每秒播放的图片数）
    loop: int = 0,         # 循环次数（0=无限循环，1=播放1次）
    img_size: tuple = None,# 统一图片尺寸 (宽, 高)，None则用第一张图尺寸
    quality: bool = True   # 是否优化动图体积
):
    """
    使用Pillow将多张图片拼接为GIF动图
    """
    # 1. 筛选并排序图片（按文件名升序，避免顺序混乱）
    valid_ext = ('.png', '.jpg', '.jpeg', '.bmp', '.tif')
    img_paths = [
        os.path.join(img_dir, f)
        for f in sorted(os.listdir(img_dir))
        if f.lower().endswith(valid_ext)
    ]
    
    if not img_paths:
        raise ValueError(f"文件夹 {img_dir} 中未找到有效图片！")
    
    # 2. 读取并预处理图片（统一尺寸、保留透明通道）
    frames = []
    for idx, img_path in enumerate(img_paths):
        try:
            # 打开图片，转为RGBA（避免透明通道丢失）
            img = Image.open(img_path).convert("RGBA")
            
            # 统一图片尺寸
            if img_size is None:
                if idx == 0:  # 以第一张图尺寸为基准
                    img_size = img.size
            img = img.resize(img_size, Image.Resampling.LANCZOS)  # 高质量缩放
            
            frames.append(img)
            print(f"已加载：{img_path}")
        except Exception as e:
            print(f"跳过损坏图片 {img_path}：{e}")
    
    if not frames:
        raise ValueError("无有效图片可生成动图！")
    
    # 3. 保存为GIF（计算每帧延迟时间，单位：毫秒）
    duration = int(1000 / fps)
    frames[0].save(
        output_gif,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=loop,
        disposal=2,  # 每帧播放后清空，避免残留
        optimize=quality  # 开启优化，减小GIF体积
    )
    print(f"\n动图已生成：{output_gif}（尺寸：{img_size}，帧率：{fps}）")

# ------------------- 调用示例 -------------------
if __name__ == "__main__":
    # 配置参数
    IMG_FOLDER = "pic2"    # 存放图片的文件夹（需提前创建）
    OUTPUT_GIF = "result2.gif"# 输出动图名称
    FPS = 40                  # 帧率（值越小越慢）
    LOOP = 0                 # 无限循环
    IMG_SIZE = None    # 统一缩放到800x600（可选，设为None则不缩放）
    
    # 执行转换
    images_to_gif_pillow(
        img_dir=IMG_FOLDER,
        output_gif=OUTPUT_GIF,
        fps=FPS,
        loop=LOOP,
        img_size=IMG_SIZE
    )
