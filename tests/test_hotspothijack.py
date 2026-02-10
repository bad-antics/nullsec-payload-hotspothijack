import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_hotspothijack.core import HotspotAnalyzer

class TestHotspot(unittest.TestCase):
    def test_identify(self):
        h=HotspotAnalyzer()
        r=h.identify_hotspot("attwifi")
        self.assertTrue(r["known"])
    def test_hijack(self):
        h=HotspotAnalyzer()
        r=h.detect_hijack("AA:BB:CC:DD:EE:FF","11:22:33:44:55:66","TestAP")
        self.assertTrue(r["hijacked"])

if __name__=="__main__": unittest.main()
