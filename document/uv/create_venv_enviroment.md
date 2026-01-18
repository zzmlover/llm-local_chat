

在 Python 项目中使用 uv（由 Astral 开发的超快 Python 包安装器和解析器）来初始化项目并管理虚拟环境，是一种现代化、高效的方式。

uv 支持创建虚拟环境、依赖管理、项目初始化等操作（从 v0.1+ 起逐步完善对项目结构的支持）。

以下是 使用 uv 初始化 Python 项目并设置虚拟环境 的完整流程：

✅ 前提：安装 uv

如果你还没安装 uv，先通过以下方式之一安装：

使用 pip（推荐）
pip install uv

或使用官方一键安装脚本（Linux/macOS/WSL）
curl -LsSf https://astral.sh/uv/install.sh | sh

Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

安装后验证：

uv --version

🧱 步骤 1：创建项目目录并初始化

mkdir my-python-project
cd my-python-project

可选：初始化 Git（推荐）
git init
echo "pycache/" >> .gitignore
echo ".venv/" >> .gitignore

uv 默认将虚拟环境创建在 .venv 目录下，建议加入 .gitignore。

🌐 步骤 2：使用 uv 创建虚拟环境

uv venv

这会在当前目录下创建一个名为 .venv 的虚拟环境（使用系统默认 Python 版本）。

如果你想指定 Python 版本（如 3.11），可以：
uv venv --python 3.11
🔌 步骤 3：激活虚拟环境（可选，但推荐）

虽然 uv 的很多命令（如 uv pip install）会自动使用 .venv，但为了在 shell 中直接使用 python/pip，建议激活：

- Linux/macOS/WSL:
    source .venv/bin/activate
  

- Windows (cmd):
    .venvScriptsactivate
  

- Windows (PowerShell):
    .venvScriptsActivate.ps1
  

激活后，命令行前缀通常会显示 (.venv)。

📦 步骤 4：初始化项目依赖（可选：生成 pyproject.toml）

目前 uv 尚不提供类似 poetry init 的交互式项目初始化命令（截至 2026 年初），但你可以手动创建 pyproject.toml，或用其他工具生成后由 uv 管理依赖。

方式 A：手动创建最小 pyproject.toml

pyproject.toml
[project]
name = "my-python-project"
version = "0.1.0"
description = "A sample project using uv"
authors = [{name = "Your Name", email = "you@example.com"}]
requires-python = ">=3.9"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

方式 B：使用 hatch / pdm / poetry 初始化后再用 uv（不推荐混合使用）

建议：直接用 uv + 手动 pyproject.toml 是最干净的方式。

➕ 步骤 5：使用 uv 安装依赖

安装生产依赖
uv pip install requests httpx  # 示例包

这会自动安装到 .venv 中，并更新 uv.lock（如果启用了 lock）。

⚠️ 注意：uv 默认 不会自动生成 requirements.txt 或 pyproject.toml 依赖列表。你需要手动维护 pyproject.toml 中的 dependencies 字段。

推荐做法：手动编辑 pyproject.toml，然后同步安装

1. 编辑 pyproject.toml：
      dependencies = ["requests>=2.31", "httpx"]
   

2. 同步安装（确保环境与声明一致）：
      uv pip sync pyproject.toml
   
   > ❌ 注意：截至 2026 年初，uv pip sync 仅支持 requirements.txt 格式，不直接支持 pyproject.toml。

   所以更实际的做法是：

      # 手动安装你在 pyproject.toml 中声明的包
   uv pip install requests httpx
   

   或者导出依赖：

      uv pip freeze > requirements.txt

🔒（可选）生成 lock 文件

uv 支持生成 uv.lock 文件（类似 poetry.lock）：

uv lock

这会根据 pyproject.toml 解析并锁定依赖版本，生成 uv.lock。

然后你可以用：

uv sync

来根据 uv.lock 安装所有依赖（包括开发依赖，如果配置了的话）。

✅ 前提：你的 pyproject.toml 必须符合 PEP 621 标准。

🛠 完整示例流程

1. 创建项目
mkdir my-app && cd my-app
git init
echo ".venv" >> .gitignore

2. 创建虚拟环境
uv venv

3. 激活（可选）
source .venv/bin/activate  # Linux/macOS

4. 创建 pyproject.toml（手动）
cat > pyproject.toml =3.9"
dependencies = ["requests"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
EOF

5. 安装依赖
uv pip install requests

6. （可选）生成 lock 文件
uv lock

7. 运行代码
echo 'import requests; print(requests.version)' > main.py
python main.py

🔄 与 GitHub 集成

当你把项目推到 GitHub 后，其他人克隆后只需：

git clone https://github.com/you/my-app.git
cd my-app
uv venv      # 创建虚拟环境
uv sync      # 如果有 uv.lock
或
uv pip install -r requirements.txt  # 如果你导出了 requirements

✅ 总结：uv 项目初始化核心命令
功能         命令
创建虚拟环境    uv venv
安装包         uv pip install
导出依赖       uv pip freeze > requirements.txt
生成 lock     uv lock
同步 lock     uv sync
查看 Python 版本   uv python list

💡 提示：uv 发展迅速，未来可能会加入 uv init 命令来自动生成 pyproject.toml。关注 https://github.com/astral-sh/uv 获取最新功能。

如有具体需求（如添加 dev 依赖、脚本入口等），也可以继续问我！