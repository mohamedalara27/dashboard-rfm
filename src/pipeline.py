import pandas as pd
from sqlalchemy import text 

from config import engine 

rfm = pd.read_sql("SELECT*FROM rfm_client",engine)

#print(rfm.head())

print(rfm.shape())