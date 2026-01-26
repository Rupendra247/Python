class Vehicle:
    def __init__(self,make,model):
        self._make = make
        self._model = model
        self._state = 'stopped'
    
    def move(self):
        print('I am moving')
        self._state = 'moving'
    
    def stop(self):
        print('I now stop')
        self._state = 'stopped'
    
    def get_make(self):
        return self._make
    
    def get_model(self):
        return self._model
    
    def get_state(self):
        return self._state
    
    def __str__(self):
        return f'{self.get_make()} {self.get_model()} is {self.get_state()}'
    
class Bus(Vehicle):
    def __init__(self, make, model, decks):
        Vehicle.__init__(self, make, model)
        self._decks_no = decks
        self._state = 'Not in use'
        self._route = ['New Street', 'Billring', 'Moor street' , 'BCU']
        self.current_stop = 0
    
    def get_route(self):
        return '-'.joint(self._route)
    
    def move(self):
        if self._current_stop == len(self._route) -1 :
            print('I am finished for today')
            return  
        previous = self._route[self._current_stop]
        self._current_stop += 1
        next_stop = self._route[self._current_stop]

        print(f'The bus was at {previous} and is moving to {next_stop}.')
        self._state = 'moving'

    def stop(self):
        print('I am a non-stop bus.')

    
    def set_decks_no(self,deck):
        self._decks_no = deck

    def get_decks_no(self):
        return self._decks_no
    
class Car(Vehicle):
    def __init__(self, make, model, doors):
        Vehicle.__init__(self, make, model)
        self._doors_no = doors
    
    def set_door_no(self,number):
        self._door_no = number

    def get_doors_no(self):
        return self._doors_no
    
    def __str__(self):
        return f'{self.get_make} with  {self.get_doors_no()} doors is {self.get_state()}'
