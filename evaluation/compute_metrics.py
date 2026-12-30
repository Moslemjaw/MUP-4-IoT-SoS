"""Recomputes the coupling, cohesion and reusability factors reported in the paper."""
import csv, pathlib
here = pathlib.Path(__file__).parent

def factors(total_coupling, cohesion, services, operations):
    f = services + operations
    return total_coupling / (f*f - f), cohesion / (f*f - f), cohesion / total_coupling

def read(name):
    rows = list(csv.DictReader(open(here / name)))
    total = lambda k: sum(int(r[k]) for r in rows)
    return (total('direct_consumer_calls') + total('indirect_consumer_calls'), total('calls_to_other_services'), len(rows), total('operations'))

def show(label, values):
    print(f'{label:<46} CoupF {values[0]:.4f}  CohF {values[1]:.4f}  ResF {values[2]:.4f}')

tc, cm, ns, no = read('calls_proposed.csv')
show('Proposed (choreographer not counted)', factors(tc, cm, ns, no))
for calls in (4, 11):  # one choreographer: 4 operations, 1 call to another service
    show(f'Proposed (choreographer with {calls} direct calls)', factors(tc + calls, cm + 1, ns + 1, no + 4))
show('InterSCity', factors(*read('calls_interscity.csv')))
show('SmartCityWare', factors(*read('calls_smartcityware.csv')))
