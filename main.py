#flask server probably goes in here i think, can remove my comments, i was testing netmiko/server login issues here. 

from flask import Flask, redirect, url_for
from src.network.protocols import buildLINK
from src.utils.helpers import saveGOround
from pathlib import Path




app = Flask(__name__)
router = buildLINK()
saveTECH = saveGOround()

@app.route("/")
def home():
    numSAVES = saveTECH.numSAVES()
    maxSAVES = saveTECH.maxSAVES


    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                background-color: #0b1120;
                margin: 0;
            
            }}
            .stage {{
                display: flex;
                justify-content: left;
                gap: 25px;
                margin-top: 120px;
                margin-left: 30px;
                flex-direction: column;
                align-items: flex-start;
            }}
            .witch-glass {{
                background-color: #111222;
                width: 300px;
                height: 300px;
                margin-top: 120px;
                margin-left: 60px;
            }}
            .press-1 {{
                background-color: #b8860b;
                color: #ffffff;
                padding: 6px 10px;
                border-radius: 120px;
                border: none;
            }}
            .press-1:hover {{
                background-color: #ffd700;
            }}
            .layout {{
                display: flex;
                flex-direction: row;
                gap: 30px;
            }}
        </style>
    </head>
    <body>
        <div class="layout">

            <div class="stage">
                <button class="press-1"> Running </button>
                <button class="press-1" data-save="5"> 5 </button>
                <button class="press-1" data-save="4"> 4 </button>
                <button class="press-1" data-save="3"> 3 </button>
                <button class="press-1" data-save="2"> 2 </button>
                <button class="press-1" data-save="1"> 1 </button>
            </div>

            <div class="witch-glass">
                <h2> Running Test! </h2>
                <p id="save-content">Select Save to View!</p>
            </div>
        </div>
    <script>
        const buttons = document.querySelectorAll(".press-1");

        buttons.forEach(button => {{
            button.addEventListener("click", function() {{
            
                if (!button.dataset.save) return;
                const saveNUM = parseInt(button.dataset.save,10);
                fetch("/save/" + saveNUM)
                .then(response => response.text())
                .then(data => {{
                    document.querySelector("#save-content").textContent = data;
                }});

            }});
        }});
    </script>
    </body>
    </html>    
    """

@app.route("/pull", methods=["POST"])
def pull_config():
    live_cfg = router.show_running_config()
    saveTECH.keepSAVES(live_cfg)
    return redirect(url_for("home"))

@app.route("/save/<int:saveNUM>")
def get_save(saveNUM):
    save_path = Path(__file__).resolve().parent / "backups" / f"save_{saveNUM}.cfg"
    viewSAVE = save_path.read_text(encoding="utf-8")
    return viewSAVE






if __name__ == "__main__":
    app.run(debug=True)




# from netmiko import ConnectHandler

# def thing():
#     device = {
#         'device_type': 'cisco_ios',
#         'host': 'devnetsandboxiosxec9k.cisco.com',
#         'username': 'dchero34',
#         'password': '',
#         'port': 22,
#     }
#     return device


# def get_running_config(device):
#     with ConnectHandler(**device) as devCONNECT:
#         return devCONNECT.send_command('show running-config')


# if __name__ == "__main__":
#     device = thing()
#     print(get_running_config(device)[:300])
