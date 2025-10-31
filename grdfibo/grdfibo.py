import sys
import glx.apphelper
import glx.helper as helper
import os

CONFIG_TEMPLATE = "config_template.toml"
APPNAME = "grdfibo"
__version__ = "0.0.1"


def main(community_name=None):
    config_template = os.path.join(os.path.dirname(os.path.abspath(__file__)),CONFIG_TEMPLATE)
    config = helper.load_app_config(community_name,APPNAME,config_template)
    if not config:
        return False
    
    glx.apphelper.appupdate(calc_value,APPNAME,config,"grd",community_name) 

def calc_value(asset_list):
    ecount = len(asset_list)
    if ecount >= 144:
        return 2
    elif ecount >= 89:
        return 1.75
    elif ecount >= 55:
        return 1.5
    elif ecount >= 34:
        return 1.25
    elif ecount >= 21:
        return 1
    elif ecount >= 13:
        return 0.75
    elif ecount >= 8:
        return 0.5
    elif ecount >= 5:
        return 0.25
    else:
        return 0

if __name__ == "__main__":
    main()
