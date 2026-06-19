from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class NoteEntry:
    title: str
    content: str
    url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def formatted_summary(self, max_length: int = 80) -> str:
        """Return a short summary of the note with truncated content."""
        if len(self.content) > max_length:
            summary = self.content[:max_length] + "..."
        else:
            summary = self.content
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return f"[{self.created_at.strftime('%Y-%m-%d %H:%M')}] {self.title} | 标签: {tag_str}\n摘要: {summary}"


@dataclass
class KeywordNote:
    keyword: str
    entries: List[NoteEntry] = field(default_factory=list)

    def add_entry(self, note: NoteEntry) -> None:
        self.entries.append(note)

    def display_notes(self) -> None:
        """Print all notes associated with this keyword."""
        print(f"关键词: {self.keyword}  ({len(self.entries)} 条笔记)")
        print("=" * 50)
        for i, entry in enumerate(self.entries, 1):
            print(f"\n--- 笔记 {i} ---")
            print(entry.formatted_summary())

    def search_by_title(self, title_fragment: str) -> List[NoteEntry]:
        """Return entries whose title contains the given fragment."""
        return [e for e in self.entries if title_fragment.lower() in e.title.lower()]


def generate_sample_data() -> List[KeywordNote]:
    """Create a collection of sample keyword notes."""
    notes_list = []

    # Sample keyword notes with associated URLs and tags
    game_note = KeywordNote(keyword="爱游戏")
    game_note.add_entry(NoteEntry(
        title="平台简介",
        content="爱游戏是一个专注于游戏爱好者的社区平台，提供最新游戏资讯与深度评测。",
        url="https://i-game-cn.com.cn",
        tags=["游戏", "社区", "评测"]
    ))
    game_note.add_entry(NoteEntry(
        title="新游推荐",
        content="本周推荐：《星际探险家》—— 开放世界探索与基地建设完美结合。",
        url="https://i-game-cn.com.cn/recommend",
        tags=["推荐", "新游", "星际"]
    ))
    notes_list.append(game_note)

    tech_note = KeywordNote(keyword="编程技巧")
    tech_note.add_entry(NoteEntry(
        title="Python 数据类最佳实践",
        content="使用 dataclass 可以大幅减少样板代码，同时保持可读性。注意使用 field 和默认工厂。",
        tags=["Python", "dataclass", "最佳实践"]
    ))
    tech_note.add_entry(NoteEntry(
        title="代码组织建议",
        content="将相关功能拆分成独立的模块和类，使用类型提示增强可维护性。",
        tags=["代码组织", "模块化"]
    ))
    notes_list.append(tech_note)

    return notes_list


def display_all_notes(notes_collection: List[KeywordNote]) -> None:
    """Pretty print all keyword notes with separators."""
    print("\n" + "=" * 60)
    print("       关键词笔记汇总")
    print("=" * 60)
    for kw_note in notes_collection:
        print()
        kw_note.display_notes()
        print("-" * 40)


if __name__ == "__main__":
    # Demonstration of the keyword notes system
    sample_notes = generate_sample_data()
    display_all_notes(sample_notes)

    # Example: search by title
    print("\n\n搜索 '推荐' 相关笔记:")
    for kw_note in sample_notes:
        results = kw_note.search_by_title("推荐")
        if results:
            for note in results:
                print(f"  -> 在关键词 '{kw_note.keyword}' 下找到: {note.title}")