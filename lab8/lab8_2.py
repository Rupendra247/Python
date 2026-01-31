class BMI:
    def __init__(self):
        self.weight = 0
        self.height = 0

    def set_weight(self,w:float) -> None: 
        self.weight = w

    def set_height(self,h:float) -> None:
        self.height = h 

    def _cal_BMI(self) -> float:
        if self.height == 0:
            return 0
        return self.weight / (self.height ** 2)
    
    def display_BMI(self) -> None :
        bmi = self._cal_BMI()
        print(f'BMI is {bmi:.2f}.')

