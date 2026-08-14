from src.svc_0003_01 import Rec_0003_01, Proc_0003_01, report_0003_01
def test_total_0003_01():
    assert Rec_0003_01(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0003_01():
    r = Rec_0003_01(2, "b", qty=2, price_cents=500)
    assert Proc_0003_01().discount(r, 10) >= 0
def test_report_0003_01():
    recs = [Rec_0003_01(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0003" in report_0003_01(recs)
