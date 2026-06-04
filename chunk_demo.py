"""Markdown 文件按标题分块 —— RAG 分块的雏形"""

def chunk_markdown(filepath: str) -> list[dict]:
    """按标题把 Markdown 拆成多个块"""
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    chunks: list[dict] = []
    current_title = "无标题"
    current_lines: list[str] = []

    for line in lines:
        if line.startswith("# "):
            # 遇到一级标题，保存上一块，开新块
            if current_lines:
                chunks.append({
                    "title": current_title,
                    "content": "".join(current_lines).strip(),
                    "char_count": sum(len(l) for l in current_lines)
                })
            current_title = line.strip().lstrip("# ")
            current_lines = [line]
        else:
            current_lines.append(line)

    # 别忘了最后一块
    if current_lines:
        chunks.append({
            "title": current_title,
            "content": "".join(current_lines).strip(),
            "char_count": sum(len(l) for l in current_lines)
        })

    return chunks


if __name__ == "__main__":
    # 先创建一个测试用的 Markdown 文件
    test_md = """# Python 基础
Python 是一门简洁的编程语言。
支持列表推导式和字典操作。

# FastAPI 入门
FastAPI 是一个高性能 Web 框架。
基于 Pydantic 做数据验证。

# RAG 原理
RAG 是检索增强生成的缩写。
核心流程：文档解析 → 分块 → 向量化 → 检索 → 生成。
"""

    with open("test.md", "w", encoding="utf-8") as f:
        f.write(test_md)

    # 运行分块
    result = chunk_markdown("test.md")
    for chunk in result:
        print(f"标题: {chunk['title']}")
        print(f"字符数: {chunk['char_count']}")
        print(f"内容: {chunk['content'][:50]}...")
        print("---")