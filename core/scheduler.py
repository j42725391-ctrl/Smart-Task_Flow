from datetime import datetime, timedelta
from core.priority_engine import PriorityEngine


class SmartScheduler:

    def __init__(self):
        self.engine = PriorityEngine()

    def generate_schedule(
        self,
        tasks,
        start_time="09:00",
        end_time="17:00",
        break_start="13:00",
        break_end="14:00"
    ):

        ranked = self.engine.generate_priority_queue(tasks)

        current = datetime.strptime(start_time, "%H:%M")
        finish = datetime.strptime(end_time, "%H:%M")

        lunch_start = datetime.strptime(break_start, "%H:%M")
        lunch_end = datetime.strptime(break_end, "%H:%M")

        result = []

        for item in ranked:

            task = item["task"]

            duration = float(task["estimated_hours"])

            if duration <= 0:
                continue

            if current >= lunch_start and current < lunch_end:
                current = lunch_end

            task_end = current + timedelta(hours=duration)

            if current < lunch_start < task_end:
                current = lunch_end
                task_end = current + timedelta(hours=duration)

            if task_end > finish:
                continue

            result.append({
                "task_id": task["task_id"],
                "title": task["title"],
                "priority": task["priority"],
                "start": current.strftime("%H:%M"),
                "end": task_end.strftime("%H:%M"),
                "hours": duration
            })

            current = task_end

        return result