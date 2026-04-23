#!/usr/bin/env python3
import os
import json

def create_progress_files():
    """为所有子目录创建进度文件"""
    # 定义所有子目录
    directories = [
        "01_计算机基础/01_数据结构与算法",
        "01_计算机基础/02_操作系统",
        "01_计算机基础/03_计算机网络",
        "01_计算机基础/04_数据库原理",
        "02_后台开发/01_服务器架构",
        "02_后台开发/02_API设计",
        "02_后台开发/03_微服务",
        "02_后台开发/04_DevOps",
        "02_后台开发/05_容器技术",
        "03_大数据技术/01_Hadoop生态",
        "03_大数据技术/02_Spark",
        "03_大数据技术/03_流处理",
        "03_大数据技术/04_数据仓库",
        "03_大数据技术/05_数据湖",
        "04_AI_ML基础/01_机器学习基础",
        "04_AI_ML基础/02_深度学习",
        "04_AI_ML基础/03_NLP",
        "04_AI_ML基础/04_推荐系统",
        "05_云原生技术/01_云平台服务",
        "05_云原生技术/02_Kubernetes",
        "05_云原生技术/03_服务网格"
    ]
    
    for directory in directories:
        # 提取标题（去除数字前缀）
        title_parts = directory.split('/')
        title = title_parts[-1].replace('_', ' ')
        # 去除数字前缀
        title = ''.join([c for c in title if not c.isdigit() and c != '_']).strip()
        
        # 创建进度文件内容
        progress_data = {
            "title": title,
            "tasks": [
                {
                    "id": 1,
                    "name": "基础概念学习",
                    "subtasks": []
                },
                {
                    "id": 2,
                    "name": "核心技术掌握",
                    "subtasks": []
                },
                {
                    "id": 3,
                    "name": "实践项目练习",
                    "subtasks": []
                },
                {
                    "id": 4,
                    "name": "高级应用探索",
                    "subtasks": []
                }
            ],
            "custom_notes": "",
            "resources": [],
            "learning_path": []
        }
        
        # 确保目录存在
        os.makedirs(directory, exist_ok=True)
        
        # 写入进度文件
        progress_file = os.path.join(directory, 'progress.json')
        with open(progress_file, 'w', encoding='utf-8') as f:
            json.dump(progress_data, f, ensure_ascii=False, indent=4)
        
        print(f"Created progress file for: {directory}")

if __name__ == "__main__":
    create_progress_files()