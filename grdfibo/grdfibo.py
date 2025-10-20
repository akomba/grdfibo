import sys
from glx.apphelper import *

APPNAME = "grdfibo"
__version__ = "0.0.1"


CONFIG_TEMPLATE= { 
    "attribute_id":False,
    "collection_id":1
}

def main(community_name=None):
    appupdate(calc_value,APPNAME,CONFIG_TEMPLATE,__version__,"grd",community_name) 

def calc_value(ecount):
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
