# 简洁中学教育AI助手

这是一个基于MoFA框架和DeepSeek API构建的简洁中学教育智能助手。

## 功能特性

- 支持中学各科问题解答（数学、语文、英语、物理、化学、生物、历史、地理等）
- 基于DeepSeek大语言模型
- 简洁的两节点架构设计

## 快速开始

### 1. 启动数据流
```bash
cd /root/code/education-agent-project/examples/simple-education

# 启动 Dora 服务
dora up

# 构建并运行数据流
dora build education_dataflow.yml
dora start education_dataflow.yml
```

### 2. 测试交互
```bash
# 在另一个终端运行输入节点
terminal-input

# 输入测试问题
> 请解释一下二次函数的顶点公式
> 什么是光合作用？
> 如何写好一篇议论文？
```

## 系统架构

```
用户输入 → terminal-input → education-assistant → 智能回答
                    ↑                              ↓
                    ←──────── 结果展示 ←─────────
```

## 节点说明

1. **terminal-input**: 终端输入节点，负责接收用户输入并显示结果
2. **education-assistant**: 教育AI助手节点，使用DeepSeek API处理教育问题

## 环境配置

确保 `.env.secret` 文件包含正确的DeepSeek API密钥：
```
DEEPSEEK_API_KEY=your_deepseek_api_key_here
```
