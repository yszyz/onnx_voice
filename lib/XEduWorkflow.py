import os
import numpy as np
from .Workflow import Workflow as OriginalWorkflow


class Workflow:
    """
    XEdu.hub兼容的Workflow类，用于语音识别
    支持通过repo参数初始化，并提供与XEdu.hub一致的接口
    """
    
    def __init__(self, task=None, repo=None, checkpoint=None, download_path=None):
        """
        初始化Workflow实例
        
        参数:
            task: 任务类型（可选）
            repo: 模型仓库路径，格式为'username/repo_name'
            checkpoint: 模型权重文件路径
            download_path: 模型下载路径
        """
        self.task = task
        self.repo = repo
        self.checkpoint = checkpoint
        self.download_path = download_path
        self.workflow = None
        
        # 初始化原始Workflow，但暂不加载模型
        # 模型将在inference时根据model_path参数加载
        self.workflow = OriginalWorkflow()
    
    def inference(self, data, model_path=None, **kwargs):
        """
        执行语音识别推理
        
        参数:
            data: 音频文件路径（wav格式）
            model_path: ONNX模型文件路径
            **kwargs: 其他参数
            
        返回:
            res: 原始推理结果
            format_res: 格式化后的推理结果
        """
        if not model_path:
            raise ValueError("必须提供model_path参数")
        
        if not os.path.exists(data):
            raise FileNotFoundError(f"音频文件不存在: {data}")
            
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"模型文件不存在: {model_path}")
        
        # 执行推理
        block_results, final_result = self.workflow.inference(audio_path=data, model_path=model_path)
        
        # 原始结果
        res = {
            'block_results': block_results,
            'final_result': final_result
        }
        
        # 格式化结果，使其更友好
        format_res = {
            'class': final_result['class'],
            'confidence': final_result['confidence'],
            'occurrence_percentage': final_result['occurrence_percentage'],
            'total_blocks': final_result['total_blocks'],
            'block_count': len(block_results)
        }
        
        return res, format_res
    
    @staticmethod
    def support_task():
        """
        返回支持的任务列表
        """
        return ['audio_recognition', 'voice_classification']
    
    def __str__(self):
        return f"Workflow(repo={self.repo}, task={self.task})"