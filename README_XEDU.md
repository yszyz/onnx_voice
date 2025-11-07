# XEdu.hub 适配指南

本文档说明如何将您的语音识别模型适配到 XEdu.hub，使其可以通过 `model = wf(repo='your_username/your_model')` 的方式使用。

## 已适配的文件

1. **lib/XEduWorkflow.py** - XEdu.hub 兼容的 Workflow 类
2. **demo_xedu.py** - 使用示例

## 如何上传到 XEdu.hub

要将您的模型上传到 XEdu.hub，使其可以通过 repo 参数访问，您需要执行以下步骤：

### 1. 准备仓库结构

在 GitHub 上创建一个新的仓库，建议按照以下结构组织文件：

```
your_voice_model/
├── lib/
│   ├── Workflow.py           # 原始的工作流类
│   └── XEduWorkflow.py       # XEdu.hub 兼容的工作流类
├── model.onnx               # 您的 ONNX 模型文件
├── README.md                # 模型说明文档
└── requirements.txt         # 依赖库列表
```

### 2. 完善 requirements.txt

确保您的 requirements.txt 文件包含所有必要的依赖：

```
onnxruntime
librosa
numpy
# 如果支持 webm 格式，还需要：
pydub
```

### 3. 上传到 GitHub

将代码推送到 GitHub 仓库。

### 4. 向 XEdu.hub 注册

要让您的模型被 XEdu.hub 识别，您需要联系 XEdu 团队进行注册。通常需要提供：

- GitHub 仓库地址
- 模型描述
- 使用说明
- 支持的输入输出格式

## 使用方法

一旦您的模型被 XEdu.hub 注册，用户就可以按照以下方式使用：

```python
from XEdu.hub import Workflow as wf

# 初始化模型
model = wf(repo='your_username/your_voice_model')

# 执行推理
data = 'your_audio.wav'  # 音频文件路径
res, format_res = model.inference(data=data, model_path='local_model.onnx')

# 输出结果
print(res)         # 原始结果
print(format_res)  # 格式化结果
```

## 本地测试

在将模型上传到 XEdu.hub 之前，您可以使用提供的 `demo_xedu.py` 文件进行本地测试：

```bash
python demo_xedu.py
```

## 适配说明

### 核心适配点

1. **接口兼容**：创建了一个包装类，保持与 XEdu.hub 一致的接口格式
2. **参数处理**：支持通过 `repo` 参数初始化，并在 `inference` 方法中接受 `data` 和 `model_path` 参数
3. **结果格式**：返回两种格式的结果，与示例代码保持一致

### 注意事项

1. 确保您的模型文件与 `XEduWorkflow.py` 中的处理逻辑兼容
2. 音频预处理参数（如采样率、帧大小等）可能需要根据您的具体模型进行调整
3. 如果您的模型元数据格式不同，可能需要修改 `_format_output` 方法

## 自定义扩展

如果您需要添加更多功能，可以在 `XEduWorkflow.py` 中扩展 `inference` 方法，添加额外的参数支持或结果处理。

---

如有任何问题，请参考 XEdu.hub 的官方文档或联系 XEdu 团队获取帮助。