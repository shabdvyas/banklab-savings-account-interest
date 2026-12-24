def simulate(opening, monthly_deposit, annual_rate, months=12):
    balance, accrued, credited = opening, 0.0, 0.0
    for m in range(1, months+1):
        balance+=monthly_deposit
        accrued+=balance*annual_rate/12
        if m%3==0:
            balance+=accrued; credited+=accrued; accrued=0.0
    return balance, credited
def main():
    final,interest=simulate(50000,10000,0.035,12)
    deposited=50000+10000*12
    print(f"Opening Rs 50,000 + Rs 10,000/month @3.5% for 12 months")
    print(f"Total deposited Rs {deposited:,} | interest credited Rs {interest:,.2f} | final Rs {final:,.2f}")
    for rate in (0.027,0.035,0.04):
        f,i=simulate(100000,0,rate,12)
        print(f"Rs 1,00,000 idle @ {rate*100:.1f}% -> Rs {f:,.2f} (interest Rs {i:,.2f})")
    assert simulate(100000,0,0,12)==(100000,0.0)
    assert final>deposited
if __name__=="__main__": main()
