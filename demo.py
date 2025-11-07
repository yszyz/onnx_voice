from lib.Workflow import Workflow


# 初始化工作流（自动加载模型和元数据）
model = Workflow("model.onnx")

# 执行推理
block_results, final_result= model.inference("case1.webm")

# 解析结果
print("=" * 60)
print("整段音频最终结果(取置信度最高):")
print(f"  分类: {final_result['class']}, 置信度: {final_result['confidence']}%")
print(f"  总块数: {final_result['total_blocks']}")
    