"""Chapter 17. Fictional monthly costs in EUR, excluding any taxes. Python 3."""
import argparse
from decimal import Decimal as D

p = argparse.ArgumentParser(description=__doc__)
for key, default in dict(changes=200, before=120000, after=65000, cached=15000,
                         output_before=10000, output_after=10000,
                         input_rate=3, cached_rate='0.60', output_rate=12,
                         retrieval='0.026', fixed=39, minutes=2,
                         hourly=90, maintenance=4).items():
    p.add_argument('--'+key.replace('_','-'), type=D, default=D(default))
a = p.parse_args()
if any(not v.is_finite() or v < 0 for v in vars(a).values()) or a.changes != int(a.changes):
    p.error('Use non-negative numbers and an integer change count.')
before = (a.before*a.input_rate + a.output_before*a.output_rate)/D(1000000)
after = (a.after*a.input_rate + a.cached*a.cached_rate + a.output_after*a.output_rate)/D(1000000) + a.retrieval
delta = before - after
invoice = a.changes*delta - a.fixed
minutes = a.changes*a.minutes
capacity = minutes*a.hourly/60
care = a.maintenance*a.hourly
print(f'Variable cost per change     {before:.4f} -> {after:.4f} EUR')
print(f'Monthly direct savings       {invoice:.2f} EUR')
print(f'Review minutes released      {minutes}')
print(f'Capacity value               {capacity:.2f} EUR')
print(f'Maintenance value            {care:.2f} EUR')
print(f'Net including capacity       {invoice+capacity-care:.2f} EUR')
if delta>0:
    print('Direct break-even volume    ', int((a.fixed/delta).to_integral_value(rounding='ROUND_CEILING')))
else:
    print('No positive variable savings. More volume will not cover fixed costs.')
