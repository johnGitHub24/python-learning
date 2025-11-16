from dataclasses import dataclass, field
from typing import List


# 使用 dataclass 讓類別自動產生 __init__/__repr__/__eq__ 等樣板程式
@dataclass
class Task:
    title: str
    done: bool = False
    # 使用 default_factory 以避免可變型別的預設參數陷阱
    tags: List[str] = field(default_factory=list)

    def mark_done(self) -> None:
        self.done = True


@dataclass
class Project:
    name: str
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def progress(self) -> float:
        # 回傳已完成任務的百分比（0~100）
        if not self.tasks:
            return 0.0
        completed = sum(1 for t in self.tasks if t.done)
        return completed / len(self.tasks) * 100.0


if __name__ == "__main__":
    p = Project("Learning Python")
    p.add_task(Task("Basics", tags=["intro"]))
    p.add_task(Task("Functions"))
    p.tasks[0].mark_done()
    print(p)  # 自動生成的 __repr__ 便於除錯與觀察
    print(f"Progress: {p.progress():.1f}%")


