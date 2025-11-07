lib，核心推理代码
其他硬件例程，硬件上使用onnx推理的教程
case1.webm，测试推理的音频（例程支持音频的格式：.wav .webm）
demo.py，例程主程序
model.onnx，onnx模型文件
requirements.txt，项目所需的Python依赖库列表

## 依赖库安装说明

使用以下命令安装所需依赖：
```bash
pip install -r requirements.txt
```

### 依赖库说明

- numpy == 1.23.0：用于数值计算和数组操作
- onnxruntime == 1.13.1：用于加载和运行ONNX格式模型
- librosa == 0.11.0：用于音频分析和处理
- pydub == 0.25.1：用于音频格式转换（处理webm格式音频时需要）

> 注意：使用pydub处理webm格式时，需要额外安装ffmpeg工具支持完整功能。