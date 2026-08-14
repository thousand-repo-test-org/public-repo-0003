from src.svc_0003_19 import Rec_0003_19, Proc_0003_19, report_0003_19
def test_total_0003_19():
    assert Rec_0003_19(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0003_19():
    r = Rec_0003_19(2, "b", qty=2, price_cents=500)
    assert Proc_0003_19().discount(r, 10) >= 0
def test_report_0003_19():
    recs = [Rec_0003_19(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0003" in report_0003_19(recs)
