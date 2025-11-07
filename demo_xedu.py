# 导入XEdu兼容的Workflow类
from lib.XEduWorkflow import Workflow as wf

# 设置音频文件路径
# 注意：请替换为实际存在的wav文件路径
data = 'case1.webm'  # 或者 'your_audio.wav'

# 初始化Workflow，使用repo参数
model = wf(repo='your_username/your_voice_model')

# 执行推理，指定音频文件和模型文件路径
# 需要两个参数，前面是声音文件名（wav格式），后面是模型名称（onnx格式）
try:
    res, format_res = model.inference(data=data, model_path='model.onnx')
    
    # 输出推理结果
    print("=== 原始推理结果 ===")
    print(res)
    
    # 输出格式化后的推理结果
    print("\n=== 格式化后的推理结果 ===")
    print(f"分类: {format_res['class']}")
    print(f"置信度: {format_res['confidence']}%")
    print(f"出现百分比: {format_res['occurrence_percentage']:.2f}%")
    print(f"总块数: {format_res['total_blocks']}")
except Exception as e:
    print(f"错误: {str(e)}")
    print("请确保音频文件和模型文件路径正确，并且安装了所需的依赖库。")