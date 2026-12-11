# One whip that does both: speeds 1, 4, 16, all turning the same way, in the same weighted whip as two.py.
import numpy as np, pathlib
src = pathlib.Path(__file__).with_name('two.py').read_text()
exec(src.split("print('s, strongest crack, miss')")[0])
st, miss = run(np.array([1, 4, 16.]))[:2]
print('1:4:16 strength', st, 'miss', miss)
