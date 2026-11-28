from workers import wages
def test_wages():assert wages(10,2)==20
def test_bonus():assert wages(10,2,200)==220