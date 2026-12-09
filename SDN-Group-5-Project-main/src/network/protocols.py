from netmiko import ConnectHandler, NetmikoAuthenticationException, NetmikoTimeoutException
import os
from dotenv import load_dotenv
from src.utils.helpers import saveGOround, eFAIL

load_dotenv(override=True)

#just builds the netmiko connection to the server
#credentials are pulled from .env the .env.example shows what the .env looks like
#create a .env and use the example to input your credentials, dont upload or push your actual .env

class buildLINK:
    def __init__(self):
        self.device = {
            'device_type': 'cisco_ios',
            'host': (os.getenv('DEVNET_HOST') or "").strip(),
            'username': (os.getenv('DEVNET_USERNAME') or "").strip(),
            'password': (os.getenv('DEVNET_PASSWORD') or "").strip(),
            'port': int((os.getenv('DEVNET_PORT') or "").strip() or 22),
        }
    #trying to catch most input/format errors here
    def envCHECK(self):
        if not self.device['host'] or not self.device['username'] or not self.device['password']:
            eFAIL("Missing Credentials")
            return False
        elif self.device['host'].startswith(("http://", "https://")):
            host = self.device['host'].replace("https://", "").replace("http://", "")
            self.device['host'] = host
        return True

    def show_running_config(self):
    #error check before moving on
        if not self.envCHECK():
            return None
    #standard exception handling for netmiko
        try:
            with ConnectHandler(**self.device) as devCONNECT:
                return devCONNECT.send_command('show running-config')
        except NetmikoAuthenticationException as e:
            return eFAIL(e)
        except NetmikoTimeoutException as e:
            return eFAIL(e)
        except Exception as e:
            return eFAIL(e)   

if __name__ == "__main__":
    router = buildLINK()
    keeper = saveGOround()
    live_cfg = router.show_running_config()
    print(keeper.keepSAVES(live_cfg))
