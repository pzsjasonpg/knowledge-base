#!/usr/bin/env python3
import os
import json
import sys

def load_progress():
    """加载所有目录的进度信息"""
    progress_data = []
    
    # 遍历所有目录
    for root, dirs, files in os.walk('.'):
        if 'progress.json' in files:
            progress_file = os.path.join(root, 'progress.json')
            try:
                with open(progress_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # 添加目录路径信息
                    data['path'] = root
                    progress_data.append(data)
            except Exception as e:
                print(f"Error loading {progress_file}: {e}")
    
    return progress_data

def get_path_order(path):
    """获取路径的排序键"""
    # 提取路径中的数字部分作为排序依据
    parts = path.split(os.sep)
    order = []
    for part in parts:
        if part.startswith(tuple('0123456789')):
            # 提取数字部分
            num_part = ''.join(c for c in part if c.isdigit())
            if num_part:
                order.append(int(num_part))
    return tuple(order)

def calculate_task_progress(task):
    """计算任务进度，基于子任务完成情况"""
    subtasks = task.get('subtasks', [])
    if not subtasks:
        # 如果没有子任务，进度为0%
        return 0
    
    # 计算已完成的子任务数量
    completed = sum(1 for st in subtasks if st.get('completed', False))
    total = len(subtasks)
    return int((completed / total) * 100)

def main():
    """主函数"""
    progress_data = load_progress()
    
    # 按照路径顺序排序（从基础到高级）
    progress_data.sort(key=lambda x: get_path_order(x['path']))
    
    print("=== 知识学习进度 ===")
    print()
    
    # 统计未完成的任务
    total_tasks = 0
    completed_tasks = 0
    
    for item in progress_data:
        path = item['path']
        title = item['title']
        tasks = item['tasks']
        
        # 计算该目录的未完成任务（基于自动计算的进度）
        incomplete_tasks = [task for task in tasks if calculate_task_progress(task) < 100]
        
        print(f"【{path}】")
        print(f"标题: {title}")
        print(f"未完成任务: {len(incomplete_tasks)}/{len(tasks)}")
        
        # 显示每个任务的详情和子任务
        for task in tasks:
            task_progress = calculate_task_progress(task)
            status = "✓" if task_progress == 100 else "✗"
            print(f"  [{status}] {task['name']} (进度: {task_progress}%)")
            if task['subtasks']:
                for subtask in task['subtasks']:
                    subtask_status = "✓" if subtask.get('completed', False) else "✗"
                    print(f"      [{subtask_status}] {subtask.get('name', '')}")
        
        if not incomplete_tasks:
            print("所有任务已完成！")
        
        # 显示自定义字段
        if 'custom_notes' in item and item['custom_notes']:
            print(f"自定义笔记: {item['custom_notes']}")
        
        if 'resources' in item and item['resources']:
            print("学习资源:")
            for resource in item['resources']:
                print(f"  - {resource}")
        
        if 'learning_path' in item and item['learning_path']:
            print("学习路径:")
            for step in item['learning_path']:
                print(f"  - {step}")
        
        print()
        
        # 更新统计
        total_tasks += len(tasks)
        completed_tasks += len(tasks) - len(incomplete_tasks)
    
    # 显示总体进度
    overall_progress = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    print("=== 总体进度 ===")
    print(f"总任务数: {total_tasks}")
    print(f"已完成: {completed_tasks}")
    print(f"总体进度: {overall_progress:.1f}%")

if __name__ == "__main__":
    main()