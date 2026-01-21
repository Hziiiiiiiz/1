import yaml
import os

def load_config(path="config.yaml"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"配置文件不存在: {os.path.abspath(path)}")
    
    # 检查文件是否为空
    if os.path.getsize(path) == 0:
        raise ValueError("配置文件为空！")

    with open(path, "r", encoding="utf-8") as f:
        try:
            config = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise ValueError(f"YAML 格式错误:\n{e}")

    if config is None:
        raise ValueError("YAML 文件没有包含任何有效数据（可能只有注释或空）")

    return config



config = load_config()
print("config =", config)  # ← 加上这行

