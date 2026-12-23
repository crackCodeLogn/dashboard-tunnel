import os
import requests
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.output import mkt_data_pb2 as MarketData

simple_imnt_val_data = MarketData.SimpleImntValueData()
symbols = ['CCO.TO', 'CP.TO', 'CM.TO', 'ENB.TO', 'FTS.TO', 'VFV.TO', 'XEQT.TO', 'BNS.TO', 'VDY.TO']
simple_imnt_val_data.imnts.extend(symbols)
print(simple_imnt_val_data)

binary_payload = simple_imnt_val_data.SerializeToString()

response = requests.post(
    "http://localhost:8083/mkt/tickers/live",
    data=binary_payload,
    headers={"Content-Type": "application/x-protobuf"}
)

print("Status:", response.status_code)
print(response)
simple_imnt_val_data = MarketData.SimpleImntValueData()
simple_imnt_val_data.ParseFromString(response.content)
print(simple_imnt_val_data)