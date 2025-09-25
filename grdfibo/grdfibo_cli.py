import sys
import glx.helper as helper
from glx.api.mothership import MothershipApi
from glx.api.community import CommunityApi
from glx.collection import Collection
import time

APPNAME = "grdfibo"
__version__ = "0.0.1"

def main():
    if "--version" in sys.argv[1:]:
        print(__version__)
        exit(0)

    config_template= { 
        "grdfibo_id":False,
    }
    config = helper.load_or_create_app_config(APPNAME,config_template)
    mapi = MothershipApi()
    assets = mapi.get_asset_owners("grd")
    collection = Collection(config["community_name"],config["collection_id"])
    
    mcount = 0
    attr_to_remove = []
    cards = collection.cards()
    for card in cards:
        if card.data("owner").lower() in assets:
            mcount += 1
            ecount = len(assets[card.data("owner").lower()]) # the number of grd this card currently has
            value = calc_value(ecount)
            print("GRD:",str(card.id),ecount,value)
            card.add_attribute(config["grdfibo_id"],value)
        else:
            attr_to_remove.append(card.id)        

    if len(attr_to_remove) > 0:
        print("without grd:",len(attr_to_remove))
        capi = CommunityApi(config["community_name"])
        capi.remove_attribute_from_cards(config["collection_id"],config["grdfibo_id"],attr_to_remove)

    print("cards with grd:",mcount)
    print("member count:",len(cards))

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
