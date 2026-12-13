import heapq
from datetime import date, datetime


class PriorityEngine:

    PRIORITY_WEIGHTS = {
        "Critical": 400,
        "High": 300,
        "Medium": 200,
        "Low": 100
    }

    def calculate_score(self, task):

        base = self.PRIORITY_WEIGHTS.get(
            task["priority"], 100
        )

        try:

            deadline = datetime.strptime(
                task["deadline"], "%Y-%m-%d"
            ).date()

            days = (deadline - date.today()).days

        except (ValueError, TypeError):

            days = 999

        if days < 0:
            urgency = 180

        elif days == 0:
            urgency = 150

        elif days <= 2:
            urgency = 100

        elif days <= 7:
            urgency = 60

        else:
            urgency = 20

        return base + urgency

    def generate_priority_queue(self, tasks):

        heap = []

        for task in tasks:

            if task["status"] == "Completed":
                continue

            score = self.calculate_score(task)

            heapq.heappush(
                heap,
                (
                    -score,
                    task["deadline"] or "9999-12-31",
                    task["task_id"],
                    task
                )
            )

        result = []

        rank = 1

        while heap:

            item = heapq.heappop(heap)

            result.append({
                "rank": rank,
                "task": item[3],
                "score": -item[0]
            })

            rank += 1

        return result