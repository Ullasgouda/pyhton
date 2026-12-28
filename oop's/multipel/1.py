# 1.  Dr. Meera is preserving a 2,000-year-old artifact. She uses ChemicalTreatment and
# ClimateControl methods. Both classes define preserve_artifact(). She creates a
# MuseumPreservation class that inherits from both.
# Question: How can she ensure both treatments are applied when she calls
# preserve_artifact()?
# Hint: Think about cooperative super() calls so each parent’s method contributes to the
# final preservation score.

class ChemicalTreatment:
    def __init__(self, trate, **kwargs):
        self.chemical = trate
        super().__init__(trate=trate, **kwargs)

    def preserve_artifact(self):
        print("Chemical treatment applied")
        return super().preserve_artifact()


class ClimateControl:
    def __init__(self, trate, **kwargs):
        self.climate = trate
        super().__init__(**kwargs)

    def preserve_artifact(self):
        print("Climate control applied")


class MuseumPreservation(ChemicalTreatment, ClimateControl):

    def __init__(self, trate):
        super().__init__(trate=trate)

    def check_treatment(self):
        if self.chemical == "true" and self.climate == "true":
            print("Both treatments are getting treatment")
            self.preserve_artifact()
            print("Preservation score: 100")
        else:
            print("Both are not getting treatment")


obj1 = MuseumPreservation("true")
obj1.check_treatment()
