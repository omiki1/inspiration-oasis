# 灵感绿洲 · Inspiration Oasis

一个基于 Streamlit 与 DeepSeek API 的轻量级 AI 创意写作助手。它将灵感发散、文案润色、微故事创作与金句生成整合进一个沉浸式界面，支持流式输出和创意温度调节。

![加载动画](img/1757987883981.gif)

## 项目亮点

- **四种创作模式**：灵感发散、文案魔法、故事编织、金句工坊。
- **面向创作的交互**：按任务预设系统提示词与温度参数，减少重复操作。
- **实时流式反馈**：逐块呈现模型输出，增强生成过程的可感知性。
- **沉浸式界面**：采用 Streamlit 构建，带有深色玻璃拟态视觉风格与加载动画。
- **安全的密钥处理**：API Key 可从本机 `.env` 读取，也可在界面临时输入；密钥文件不会纳入版本控制。

## 技术栈

- Python 3.10+
- Streamlit
- OpenAI Python SDK（兼容 DeepSeek API）
- python-dotenv

## 快速开始

1. 克隆仓库并进入项目目录。

2. 创建虚拟环境并安装依赖：

   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   pip install -r requirements.txt
   ```

3. 复制环境变量示例文件，并填入自己的 DeepSeek API Key：

   ```bash
   copy .env.example .env
   ```

   `.env` 内容示例：

   ```env
   OPENAI_API_KEY=your_deepseek_api_key
   ```

4. 启动应用：

   ```bash
   streamlit run main.py
   ```

> API Key 仅保存在本地 `.env` 或当前浏览器会话中。请勿将真实密钥提交到 GitHub。

## 使用方式

在侧边栏配置 API Key，选择创作模式与温度，然后输入主题或文本并点击“生成”。

| 模式 | 适用场景 |
| --- | --- |
| 灵感发散 | 从跨界、趋势、情感、颠覆与落地等角度探索创意 |
| 文案魔法 | 将初稿改写为清新、冲击或文艺风格的文案 |
| 故事编织 | 用三个关键词生成有起承转合的微故事 |
| 金句工坊 | 围绕主题生成简洁、有洞察力的原创短句 |

## 项目结构

```text
.
├── main.py              # Streamlit 页面、交互逻辑与流式渲染
├── common.py            # LLM 调用封装
├── img/                 # 页面素材与加载动画
├── requirements.txt     # Python 依赖
├── .env.example         # 不含真实密钥的配置示例
└── .gitignore           # 忽略密钥、缓存与本地环境文件
```

## 安全说明

- `.env`、`.env.*` 和本地虚拟环境已被 `.gitignore` 忽略。
- 仓库仅保留 `.env.example`，其中没有任何真实凭据。
- 如果密钥曾被意外提交或公开，请立即在服务商控制台撤销并重新生成。

## 项目经历描述（可用于简历）

> 独立开发 AI 创意写作应用「灵感绿洲」，基于 Streamlit 与 DeepSeek API 实现多模式创意生成、提示词编排和流式响应展示；设计沉浸式玻璃拟态界面，并通过 `.env` 与 Git 忽略规则完成 API 密钥隔离，提升项目可用性与安全性。

