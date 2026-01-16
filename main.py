from ui import display
from service.address_service import ad_serv
def main():
    ad_servi=ad_serv()
    display.disp(ad_servi)
if __name__=='__main__':
    main()