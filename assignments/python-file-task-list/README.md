# 📘 Assignment: Python 文件与任务清单
## 🎯 Objective
通过制作一个可以把任务保存到文本文件并重新读取的任务清单程序，练习 Python 文件读写、列表处理和函数。
## 📝 Tasks
### 🛠️ 读取任务清单
#### Description
编写 `load_tasks()` 函数，从文本文件中读取任务。每一行表示一项任务。
#### Requirements
Completed program should:
- 接收文件名作为参数。
- 读取文件中的每一行，并去掉换行符。
- 返回一个包含所有非空任务的列表。
- 如果文件不存在，返回空列表。
- 例如，文件内容为 `Write code\nRead a book\n` 时，函数返回 `["Write code", "Read a book"]`。
### 🛠️ 添加并保存任务
#### Description
编写 `add_task()` 函数，将新任务加入任务列表，再使用文件保存结果。
#### Requirements
Completed program should:
- 接收任务列表、文件名和新任务作为参数。
- 不允许添加空白任务。
- 将新任务添加到列表末尾。
- 将列表中的每个任务各自保存为文件中的一行。
- 保存后返回更新后的任务列表。
- 如果新任务是空字符串或只包含空格，原列表不应改变。
### 🛠️ 构建完整任务清单
#### Description
完成主程序，让用户可以读取任务、添加任务并查看更新后的清单。
#### Requirements
Completed program should:
- 使用 `tasks.txt` 作为保存文件。
- 启动时读取已有任务。
- 提示用户输入一项新任务。
- 添加任务后显示编号后的完整任务清单。
- 运行程序两次时，第二次仍能读取第一次保存的任务。
