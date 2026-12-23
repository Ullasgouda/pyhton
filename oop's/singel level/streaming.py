# 8. A streaming service offers movies.
# The base Movie class stores title, duration, and rating. A StreamingMovie subclass adds platform and cost per hour.
# Question: Create a program to calculate the streaming cost of a 2.5-hour movie at ₹50 per hour.
class movie:
    def __init__(self, title, duration, rating):
        self.title = title
        self.duration = duration
        self.rating = rating

    def display(self):
        print(
            f"Title: {self.title}\nDuration:{self.duration}\nRating:{self.rating}")


class streaming_movie(movie):
    def __init__(self, title, duration, rating, platform, cost_per_hour):
        super().__init__(title, duration, rating)
        self.platform = platform
        self.cost_per_hour = cost_per_hour

    def calculation(self):
        total = self.duration*self.cost_per_hour
        print(f"the total streaming cost is {total}")


obj1 = streaming_movie("hublli hunter", 2.5, 5, "jio hortstar", 50)
obj1.display()
obj1.calculation()
