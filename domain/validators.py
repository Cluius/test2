from domain.classes import Address
from repository.repo import address_repo
def val_id(id,ad_repo:address_repo):
    if id<0 or id in ad_repo.addresses.keys():
        raise Exception("Address id is not correct")
    return True
def val_name(name):
    if len(name)<3:
        raise Exception("Address name is not in the correct format")
    return True
def val_number(number):
    if number<0:
        raise Exception("Address number needs to be positive")
    if number>100:
        raise Exception("Address number needs to be less than 100")
    return True