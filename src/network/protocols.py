from netmiko import ConnectHandler
import os
from dotenv import load_dotenv
from src.utils.helpers import saveGOround

load_dotenv(override=True)

#just builds the netmiko connection to the server
#credentials are pulled from .env the .env.example shows what the .env looks like
#create a .env and use the example to input your credentials, dont upload or push your actual .env

class buildLINK:
    def __init__(self):
        self.device = {
            'device_type': 'cisco_ios',
            'host': os.getenv('DEVNET_HOST'),
            'username': os.getenv('DEVNET_USERNAME'),
            'password': os.getenv('DEVNET_PASSWORD'),
            'port': int(os.getenv('DEVNET_PORT', 22)),
        }

    def show_running_config(self):
        with ConnectHandler(**self.device) as devCONNECT:
            return devCONNECT.send_command('show running-config')

if __name__ == "__main__":
    router = buildLINK()
    keeper = saveGOround()
    live_cfg = router.show_running_config()
    print(keeper.keepSAVES(live_cfg))
