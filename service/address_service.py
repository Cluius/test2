from domain.classes import Address
from domain.validators import *
from repository.repo import address_repo
class ad_serv:
    def __init__(self):
        self.ad_repo=address_repo()
    def add_address(self,id,name,number,x,y):
        try:
            if val_id(id,self.ad_repo) and val_name(name) and val_number(number):
                self.ad_repo.set(id,name,number,x,y)
        except Exception as e:
            print(e)
    def display_addr(self):
        for i,j in self.ad_repo.addresses.items():
            print(f"{i}:{j}")
