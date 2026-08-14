from src.svc_0003_18 import Rec_0003_18, Proc_0003_18, report_0003_18
def test_total_0003_18():
    assert Rec_0003_18(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0003_18():
    r = Rec_0003_18(2, "b", qty=2, price_cents=500)
    assert Proc_0003_18().discount(r, 10) >= 0
def test_report_0003_18():
    recs = [Rec_0003_18(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0003" in report_0003_18(recs)
