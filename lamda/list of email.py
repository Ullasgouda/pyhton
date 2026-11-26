# 3. Given a list of email subjects ["Meeting at 5", "WIN FREE CASH", "Project Update", "URGENT: CLAIM PRIZE"],
# filter out any subject written entirely in uppercase
name = list(filter(lambda x: x.isupper(), [
            "Meeting at 5", "WIN FREE CASH", "Project Update", "URGENT: CLAIM PRIZE"]))
print(name)
