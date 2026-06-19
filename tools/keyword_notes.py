from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    """Represents a single keyword note with associated metadata."""
    keyword: str
    description: str
    source_url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    importance: int = 3  # 1-5 scale

    def formatted_entry(self) -> str:
        """Return a formatted string representation of the note."""
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"[{self.keyword}]\n"
            f"  说明: {self.description}\n"
            f"  来源: {self.source_url}\n"
            f"  标签: {tag_str}\n"
            f"  重要度: {self.importance}/5\n"
            f"  创建于: {self.created_at.strftime('%Y-%m-%d %H:%M')}\n"
        )

    def short_summary(self) -> str:
        """Return a one-line summary of the note."""
        return f"{self.keyword}: {self.description[:40]}..." if len(self.description) > 40 else f"{self.keyword}: {self.description}"


@dataclass
class KeywordNoteCollection:
    """Manages a collection of KeywordNote instances."""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        """Add a single note to the collection."""
        self.notes.append(note)

    def add_notes(self, *notes: KeywordNote) -> None:
        """Add multiple notes at once."""
        self.notes.extend(notes)

    def find_by_keyword(self, keyword: str) -> Optional[KeywordNote]:
        """Find the first note matching the given keyword (case-insensitive)."""
        for note in self.notes:
            if note.keyword.lower() == keyword.lower():
                return note
        return None

    def find_by_tag(self, tag: str) -> List[KeywordNote]:
        """Return all notes that contain the specified tag."""
        return [note for note in self.notes if tag in note.tags]

    def filter_by_importance(self, min_importance: int) -> List[KeywordNote]:
        """Return notes with importance >= min_importance."""
        return [note for note in self.notes if note.importance >= min_importance]

    def format_all(self) -> str:
        """Return a formatted string of all notes."""
        if not self.notes:
            return "暂无笔记。"
        lines = ["===== 关键词笔记总览 =====\n"]
        for i, note in enumerate(self.notes, 1):
            lines.append(f"#{i}\n{note.formatted_entry()}")
        return "\n".join(lines)

    def format_short_list(self) -> str:
        """Return a compact list of all notes."""
        if not self.notes:
            return "暂无笔记。"
        return "\n".join(f"- {note.short_summary()}" for note in self.notes)


def demo_usage() -> None:
    """Demonstrate the functionality with sample data."""
    collection = KeywordNoteCollection()

    # Sample notes with the provided URL and keyword
    note1 = KeywordNote(
        keyword="华体会",
        description="华体会是一个关注体育与健康生活的社区平台，提供赛事资讯和互动交流。",
        source_url="https://index-home-hth.com.cn",
        tags=["体育", "社区", "健康"],
        importance=4,
    )

    note2 = KeywordNote(
        keyword="Python dataclass",
        description="使用Python dataclass可以简洁地定义数据容器，自动生成__init__等方法。",
        source_url="https://docs.python.org/3/library/dataclasses.html",
        tags=["Python", "编程", "数据结构"],
        importance=5,
    )

    note3 = KeywordNote(
        keyword="代码组织",
        description="良好的代码组织包括模块化、命名规范和文档注释。",
        source_url="https://example.com/code-organization",
        tags=["最佳实践", "开发"],
        importance=3,
    )

    collection.add_notes(note1, note2, note3)

    print(collection.format_all())
    print("\n--- 简短列表 ---")
    print(collection.format_short_list())

    print("\n--- 按标签查找 ---")
    for note in collection.find_by_tag("体育"):
        print(note.short_summary())

    print("\n--- 按重要度过滤 (>=4) ---")
    for note in collection.filter_by_importance(4):
        print(note.short_summary())

    print("\n--- 查找特定关键词 ---")
    found = collection.find_by_keyword("华体会")
    if found:
        print(found.formatted_entry())


if __name__ == "__main__":
    demo_usage()