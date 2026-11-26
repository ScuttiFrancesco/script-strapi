"""Entry point principale dello script."""

from __future__ import annotations


import json
import logging
import os
import time
from deserialize_excel_concorsi import create_strapi_object_concorsi, deserialize_excel_concorsi
from strapi_fields import strapi_fields as sf
from dotenv import load_dotenv
from strapi_service import insert, replace_and_update, retrieve_data, update_data, get_data_strapi
from deserialize_excel import deserialize_excel, create_strapi_object
from strapi_obj import *

load_dotenv()

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:

    """ data = dict({'idGara': 'idGara', 'title':'', 'enteAppaltante':None})   
    insert('gare-appaltos', data) """
                    
    params = {
        'filters[slug]': 'rassegna-n-3-9',
        'pLevel': 3
    }
    data = get_data_strapi('paginas', params)
    print(json.dumps(data, indent=4))
    documenti_correlati_id = 2834
    for pagina in data:
        widget_info = next(
            (
                p for p in pagina.get('spalla_destra') or []
                if p.get('__component') == 'widget.info'
            ),
            None,
        )
        links = next(
            (
                p for p in pagina.get('spalla_destra') or []
                if p.get('__component') == 'shared.contenuto'
            ),
            None,
        )
        if widget_info:
            widget_info =  dict({
                "__component": "widget.info",                
                "testo": "Informazioni",
                "slug": "media-e-comunicazione/rassegna-dellarma/informazioni"
                })
        if links and 'Edizioni Speciali' in links['editor']:
            links = 'trovato il contenuto'
        print(json.dumps(widget_info, indent=4))
        print(json.dumps(links, indent=4))
       
if __name__ == "__main__":
    main()
