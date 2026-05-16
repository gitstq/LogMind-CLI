# 🧠 LogMind-CLI

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg)](https://github.com/gitstq/LogMind-CLI)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)](requirements.txt)

**🌍 [简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)**

</div>

---

## 简体中文

### 🎉 项目介绍

**LogMind-CLI** 是一款轻量级智能日志分析与异常检测引擎，专为开发者和运维工程师打造。它能够快速解析各种格式的日志文件，自动检测异常模式，生成详细的统计报告，并以美观的终端界面展示分析结果。

**灵感来源**：在日常开发和运维工作中，我们经常需要分析大量的日志文件来定位问题。现有的工具要么过于复杂需要大量依赖，要么功能单一无法满足需求。LogMind-CLI 旨在提供一个零依赖、开箱即用的日志分析解决方案。

**自研差异化亮点**：
- 🚀 **零依赖设计**：纯Python标准库实现，无需安装任何第三方包
- 🎯 **智能格式识别**：自动识别 Apache、Nginx、Syslog、JSON 等常见日志格式
- 🔍 **异常检测引擎**：内置6大类异常模式检测（异常、超时、内存、磁盘、认证、SQL）
- 📊 **可视化输出**：彩色终端界面，支持日志级别分布、时间分布等可视化展示
- 📦 **JSON导出**：支持将分析结果导出为JSON格式，便于后续处理

### ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 📁 **多格式支持** | Apache、Nginx、Syslog、JSON等常见日志格式 | ✅ |
| 🎨 **彩色输出** | 美观的终端界面，支持日志级别颜色区分 | ✅ |
| 🔍 **异常检测** | 自动识别异常、超时、内存、认证等问题 | ✅ |
| 📊 **统计分析** | 日志级别分布、时间分布、IP统计等 | ✅ |
| 🔎 **智能过滤** | 支持按级别、正则、时间范围过滤 | ✅ |
| 📤 **JSON导出** | 导出分析报告为JSON格式 | ✅ |
| 📈 **TOP N分析** | 展示最常见的错误信息 | ✅ |
| 🗜️ **GZIP支持** | 自动识别并解压.gz格式的日志文件 | ✅ |

### 🚀 快速开始

#### 环境要求

- **Python**: 3.7 或更高版本
- **操作系统**: Linux / macOS / Windows

#### 安装步骤

**方式一：直接下载使用**

```bash
# 克隆仓库
git clone https://github.com/gitstq/LogMind-CLI.git
cd LogMind-CLI

# 直接使用
python3 logmind.py --help
```

**方式二：安装到系统**

```bash
# 安装
pip install -e .

# 使用命令
logmind --help
```

#### 快速使用

```bash
# 分析日志文件
python3 logmind.py analyze /var/log/nginx/access.log

# 分析最近1000行
python3 logmind.py analyze app.log --max-lines 1000

# 导出分析报告
python3 logmind.py analyze server.log --export report.json

# 过滤ERROR级别的日志
python3 logmind.py filter system.log --level ERROR

# 按时间范围过滤
python3 logmind.py filter app.log --since "2026-01-01" --until "2026-01-31"

# 快速统计
python3 logmind.py stats access.log
```

### 📖 详细使用指南

#### 命令说明

| 命令 | 描述 | 常用选项 |
|------|------|----------|
| `analyze` | 完整分析日志文件 | `--max-lines`, `--export`, `--level`, `--pattern` |
| `filter` | 过滤并显示日志条目 | `--level`, `--pattern`, `--since`, `--until`, `--limit` |
| `stats` | 快速统计显示 | `--max-lines` |

#### 日志级别

- 🔴 **ERROR** / FATAL / CRITICAL - 错误级别
- 🟡 **WARNING** / WARN - 警告级别
- 🟢 **INFO** - 信息级别
- ⚪ **DEBUG** - 调试级别

#### 支持的日志格式

- **Apache/Nginx**: 标准Web服务器访问日志
- **Syslog**: 系统日志格式
- **JSON**: 结构化JSON日志
- **通用格式**: 自动识别时间戳和日志级别

### 💡 设计思路与迭代规划

#### 技术选型原因

- **纯Python标准库**：确保零依赖，降低使用门槛
- **正则表达式**：灵活匹配各种日志格式
- **ANSI颜色代码**：跨平台兼容的彩色输出

#### 后续功能迭代计划

- [ ] 支持更多日志格式（CSV、自定义格式）
- [ ] 实时日志监控模式
- [ ] Web界面可视化
- [ ] 机器学习异常检测
- [ ] 日志聚合与告警

#### 社区贡献方向

- 提交Issue报告bug或建议
- 提交PR贡献代码
- 分享使用案例

### 📦 打包与部署指南

#### 打包为可执行文件

```bash
# 使用PyInstaller
pip install pyinstaller
pyinstaller --onefile --name logmind logmind.py

# 可执行文件位于 dist/logmind
```

#### 部署方式

- **本地使用**：直接运行Python脚本
- **系统安装**：通过pip安装到系统路径
- **容器化**：构建Docker镜像使用

### 🤝 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 📄 开源协议

本项目基于 [MIT](LICENSE) 协议开源。

---

## 繁體中文

### 🎉 專案介紹

**LogMind-CLI** 是一款輕量級智能日誌分析與異常檢測引擎，專為開發者和維運工程師打造。它能夠快速解析各種格式的日誌檔案，自動檢測異常模式，生成詳細的統計報告，並以美觀的終端介面展示分析結果。

**靈感來源**：在日常開發和維運工作中，我們經常需要分析大量的日誌檔案來定位問題。現有的工具要么過於複雜需要大量依賴，要么功能單一無法滿足需求。LogMind-CLI 旨在提供一個零依賴、開箱即用的日誌分析解決方案。

**自研差異化亮點**：
- 🚀 **零依賴設計**：純Python標準庫實現，無需安裝任何第三方套件
- 🎯 **智能格式識別**：自動識別 Apache、Nginx、Syslog、JSON 等常見日誌格式
- 🔍 **異常檢測引擎**：內建6大類異常模式檢測（異常、超時、記憶體、磁碟、認證、SQL）
- 📊 **視覺化輸出**：彩色終端介面，支援日誌級別分布、時間分布等視覺化展示
- 📦 **JSON匯出**：支援將分析結果匯出為JSON格式，便於後續處理

### ✨ 核心特性

| 特性 | 描述 | 狀態 |
|------|------|------|
| 📁 **多格式支援** | Apache、Nginx、Syslog、JSON等常見日誌格式 | ✅ |
| 🎨 **彩色輸出** | 美觀的終端介面，支援日誌級別顏色區分 | ✅ |
| 🔍 **異常檢測** | 自動識別異常、超時、記憶體、認證等問題 | ✅ |
| 📊 **統計分析** | 日誌級別分布、時間分布、IP統計等 | ✅ |
| 🔎 **智能過濾** | 支援按級別、正則、時間範圍過濾 | ✅ |
| 📤 **JSON匯出** | 匯出分析報告為JSON格式 | ✅ |
| 📈 **TOP N分析** | 展示最常見的錯誤資訊 | ✅ |
| 🗜️ **GZIP支援** | 自動識別並解壓.gz格式的日誌檔案 | ✅ |

### 🚀 快速開始

#### 環境要求

- **Python**: 3.7 或更高版本
- **作業系統**: Linux / macOS / Windows

#### 安裝步驟

**方式一：直接下載使用**

```bash
# 克隆倉庫
git clone https://github.com/gitstq/LogMind-CLI.git
cd LogMind-CLI

# 直接使用
python3 logmind.py --help
```

**方式二：安裝到系統**

```bash
# 安裝
pip install -e .

# 使用命令
logmind --help
```

#### 快速使用

```bash
# 分析日誌檔案
python3 logmind.py analyze /var/log/nginx/access.log

# 分析最近1000行
python3 logmind.py analyze app.log --max-lines 1000

# 匯出分析報告
python3 logmind.py analyze server.log --export report.json

# 過濾ERROR級別的日誌
python3 logmind.py filter system.log --level ERROR

# 按時間範圍過濾
python3 logmind.py filter app.log --since "2026-01-01" --until "2026-01-31"

# 快速統計
python3 logmind.py stats access.log
```

### 📖 詳細使用指南

#### 命令說明

| 命令 | 描述 | 常用選項 |
|------|------|----------|
| `analyze` | 完整分析日誌檔案 | `--max-lines`, `--export`, `--level`, `--pattern` |
| `filter` | 過濾並顯示日誌條目 | `--level`, `--pattern`, `--since`, `--until`, `--limit` |
| `stats` | 快速統計顯示 | `--max-lines` |

#### 日誌級別

- 🔴 **ERROR** / FATAL / CRITICAL - 錯誤級別
- 🟡 **WARNING** / WARN - 警告級別
- 🟢 **INFO** - 資訊級別
- ⚪ **DEBUG** - 偵錯級別

#### 支援的日誌格式

- **Apache/Nginx**: 標準Web伺服器存取日誌
- **Syslog**: 系統日誌格式
- **JSON**: 結構化JSON日誌
- **通用格式**: 自動識別時間戳記和日誌級別

### 💡 設計思路與迭代規劃

#### 技術選型原因

- **純Python標準庫**：確保零依賴，降低使用門檻
- **正則表達式**：靈活匹配各種日誌格式
- **ANSI顏色代碼**：跨平台相容的彩色輸出

#### 後續功能迭代計劃

- [ ] 支援更多日誌格式（CSV、自定義格式）
- [ ] 即時日誌監控模式
- [ ] Web介面視覺化
- [ ] 機器學習異常檢測
- [ ] 日誌聚合與告警

#### 社區貢獻方向

- 提交Issue報告bug或建議
- 提交PR貢獻代碼
- 分享使用案例

### 📦 打包與部署指南

#### 打包為可執行檔案

```bash
# 使用PyInstaller
pip install pyinstaller
pyinstaller --onefile --name logmind logmind.py

# 可執行檔案位於 dist/logmind
```

#### 部署方式

- **本地使用**：直接運行Python腳本
- **系統安裝**：通過pip安裝到系統路徑
- **容器化**：構建Docker映像使用

### 🤝 貢獻指南

1. Fork 本倉庫
2. 創建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 創建 Pull Request

### 📄 開源協議

本專案基於 [MIT](LICENSE) 協議開源。

---

## English

### 🎉 Project Introduction

**LogMind-CLI** is a lightweight intelligent log analysis and anomaly detection engine designed for developers and DevOps engineers. It can quickly parse log files in various formats, automatically detect anomaly patterns, generate detailed statistical reports, and display analysis results in a beautiful terminal interface.

**Inspiration**: In daily development and operations work, we often need to analyze large amounts of log files to locate issues. Existing tools are either too complex with many dependencies or too simple to meet our needs. LogMind-CLI aims to provide a zero-dependency, out-of-the-box log analysis solution.

**Differentiation Highlights**:
- 🚀 **Zero Dependencies**: Pure Python standard library implementation, no third-party packages required
- 🎯 **Smart Format Detection**: Automatically identifies common log formats like Apache, Nginx, Syslog, JSON
- 🔍 **Anomaly Detection Engine**: Built-in 6 categories of anomaly pattern detection (Exception, Timeout, Memory, Disk, Auth, SQL)
- 📊 **Visual Output**: Colored terminal interface with visualizations for log level distribution, time distribution, etc.
- 📦 **JSON Export**: Supports exporting analysis results to JSON format for further processing

### ✨ Core Features

| Feature | Description | Status |
|---------|-------------|--------|
| 📁 **Multi-format Support** | Apache, Nginx, Syslog, JSON and other common log formats | ✅ |
| 🎨 **Colored Output** | Beautiful terminal interface with log level color differentiation | ✅ |
| 🔍 **Anomaly Detection** | Automatically identifies exceptions, timeouts, memory, authentication issues | ✅ |
| 📊 **Statistical Analysis** | Log level distribution, time distribution, IP statistics, etc. | ✅ |
| 🔎 **Smart Filtering** | Filter by level, regex, time range | ✅ |
| 📤 **JSON Export** | Export analysis reports to JSON format | ✅ |
| 📈 **TOP N Analysis** | Display most common error messages | ✅ |
| 🗜️ **GZIP Support** | Automatically recognize and decompress .gz log files | ✅ |

### 🚀 Quick Start

#### Requirements

- **Python**: 3.7 or higher
- **OS**: Linux / macOS / Windows

#### Installation

**Method 1: Direct Download**

```bash
# Clone repository
git clone https://github.com/gitstq/LogMind-CLI.git
cd LogMind-CLI

# Use directly
python3 logmind.py --help
```

**Method 2: System Installation**

```bash
# Install
pip install -e .

# Use command
logmind --help
```

#### Quick Usage

```bash
# Analyze log file
python3 logmind.py analyze /var/log/nginx/access.log

# Analyze last 1000 lines
python3 logmind.py analyze app.log --max-lines 1000

# Export analysis report
python3 logmind.py analyze server.log --export report.json

# Filter ERROR level logs
python3 logmind.py filter system.log --level ERROR

# Filter by time range
python3 logmind.py filter app.log --since "2026-01-01" --until "2026-01-31"

# Quick statistics
python3 logmind.py stats access.log
```

### 📖 Detailed Usage Guide

#### Commands

| Command | Description | Common Options |
|---------|-------------|----------------|
| `analyze` | Complete log file analysis | `--max-lines`, `--export`, `--level`, `--pattern` |
| `filter` | Filter and display log entries | `--level`, `--pattern`, `--since`, `--until`, `--limit` |
| `stats` | Quick statistics display | `--max-lines` |

#### Log Levels

- 🔴 **ERROR** / FATAL / CRITICAL - Error level
- 🟡 **WARNING** / WARN - Warning level
- 🟢 **INFO** - Information level
- ⚪ **DEBUG** - Debug level

#### Supported Log Formats

- **Apache/Nginx**: Standard web server access logs
- **Syslog**: System log format
- **JSON**: Structured JSON logs
- **Generic Format**: Automatic timestamp and log level recognition

### 💡 Design Philosophy & Roadmap

#### Technical Choices

- **Pure Python Standard Library**: Ensures zero dependencies and low barrier to entry
- **Regular Expressions**: Flexible matching for various log formats
- **ANSI Color Codes**: Cross-platform compatible colored output

#### Future Roadmap

- [ ] Support for more log formats (CSV, custom formats)
- [ ] Real-time log monitoring mode
- [ ] Web interface visualization
- [ ] Machine learning anomaly detection
- [ ] Log aggregation and alerting

#### Community Contribution

- Submit Issues to report bugs or suggestions
- Submit PRs to contribute code
- Share use cases

### 📦 Packaging & Deployment

#### Build Executable

```bash
# Using PyInstaller
pip install pyinstaller
pyinstaller --onefile --name logmind logmind.py

# Executable located at dist/logmind
```

#### Deployment Methods

- **Local Use**: Run Python script directly
- **System Install**: Install to system path via pip
- **Containerization**: Build Docker image

### 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Create Pull Request

### 📄 License

This project is open source under the [MIT](LICENSE) license.

---

<div align="center">

**Made with ❤️ by gitstq**

⭐ Star us on GitHub — it motivates us a lot!

</div>
