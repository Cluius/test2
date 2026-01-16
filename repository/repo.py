from domain.classes import Address
class address_repo:
    def __init__(self):
        self.addresses={}
    def get(self,id):
        return self.addresses[id]
    def set(self,id,name,number,x,y):
        self.addresses[id]=[name,number,x,y]
