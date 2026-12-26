
###############################################################
## Preamble to every script. Will append the shared directory #
import sys                                                    #  
import os                                                     #
from pathlib import Path

syspth = sys.path                                             #
cwd = os.path.dirname(os.path.abspath(__file__))
os.chdir(cwd)
print(cwd)                          #
#shrddir = cwd + "\\python\\shared"                            #
#sys.path.append(shrddir)           
#shrddir = cwd + "\\python\\test"                            #
#sys.path.append(shrddir)           
sys.path.insert(0, r"J:\gPCD")
import getpass                                                #
#print(getpass.getuser())                                      #
guser = getpass.getuser()                            #
# Now do imports                                              #
###############################################################
from gbase.ParticleBase import *
import install_utilities
## Create a base class.
bc = ParticleBase("FrontEnd")
#print("Hello World\n", file=sys.stdout)
bc.Create("ParticleUtil.cfg",'make_data_dirs.log')
#print(bc.cfg.config)
sdir = input("Enter root Drive and Directory to hold the data [J:/gPCDData]: ").strip() or r"J:/gPCDData"
print(f"Data directory: {sdir}")
root = Path(sdir)
config = bc.cfg.config

for key, folder in {
    "pbqrt_src": "perfDataPQBR",
    "pbqrt_out": "perfDataPQBRT",
    "pbqt_src": "perfDataPQB",
    "pbqt_out": "perfDataPQBT",
}.items():
    directory = root / folder
    install_utilities.create_data_dir(directory)
    config[key] = directory.as_posix()

config["input_data_dir"] = config["pbqrt_src"]
for key in ("pbqrt", "pbqt"):
    filename = Path(config[key]).name
    config[key] = (Path(config[key + "_out"]) / filename).as_posix()

bc.cfg.updateCfg()
