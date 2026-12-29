"""Run from the repository root. Synthetic fixtures only, no NFL data required."""
import ast
import io
import json
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np
import pandas as pd

# Build a controlled sample with 500 plays. Each of the first 75 has two receivers.
d=json.loads(Path('Route_Timing.ipynb').read_text(encoding='utf-8'))
for cell in d['cells']:
    if cell['cell_type'] == 'code':
        ast.parse(''.join(cell['source']))
K=['game_id','play_id','nfl_id']
rng=np.random.default_rng(42)
reg=pd.DataFrame(dict(game_id=np.arange(50),home_team_abbr='A',visitor_team_abbr='B'))
q=pd.DataFrame(dict(game_id=np.repeat(np.arange(50),10),play_id=np.tile(np.arange(10),50),nfl_id=rng.integers(1,11,500),y15=rng.normal(4,1,500),air0=rng.uniform(2,4,500),season=2025,down=1,cushion=3,runway=25,sideline=7,yards_to_go=10,team_coverage_type='man'))
q=pd.concat([q,q.head(75).assign(nfl_id=12)],ignore_index=True)
def read(name,cols):
 o=q[K].copy()
 o['possession_team']=np.where(q.game_id%2==0,'A','B')
 o['expected_points_added']=q.y15*.2-1
 o['expected_points']=.5
 o['home_team_win_probability_added']=np.where(q.game_id%2==0,1,-1)*q.y15*.005
 return o
rookies={2025:q.assign(Context=11,y30=10)}
output = io.StringIO()
with redirect_stdout(output):
    for cell in d['cells']:
        src = ''.join(cell['source'])
        if src.startswith(('def value_check(', 'def blind_sheet(')):
            exec(src)

lines = output.getvalue().splitlines()
assert len(lines) == 4 and lines[0].startswith('VALUE all 575 500 50 ')
for line in lines[:3]:
    estimates = ast.literal_eval(line.split('pct pts ')[1])
    np.testing.assert_allclose(estimates, [[0.2]*3, [0.5]*3])
assert lines[-1].startswith('REVIEW tests passed')
print('Passed syntax, play aggregation, EPA, win probability sign and scale, and review checks.')

# Screen only games with a choice, keep the teams separate, and break ties by ID.
screen_src = next(''.join(c['source']) for c in d['cells'] if ''.join(c['source']).startswith('def team_screen('))
exec(screen_src.split('def team_check(')[0])
fixture = pd.DataFrame({
    'game_id': [1, 1, 1, 1, 2],
    'play_id': [3, 2, 4, 5, 6],
    'nfl_id': [1, 2, 3, 4, 5],
    'possession_team': ['A', 'A', 'B', 'B', 'A'],
    'Context': [11, 11, 13, 10, 9],
    'y30': [9, 12, 15, 11, 10],
})
selected = team_screen(fixture)
assert selected.play_id.tolist() == [2, 5] and selected.found.tolist() == [0, 1]
assert team_screen(fixture.iloc[::-1].assign(y30=0))[K].equals(selected[K])
assert team_screen(fixture, landmark=13).found.sum() == 2
print('Passed opponent separation, singleton exclusion, ties, threshold boundary and outcome independence.')

# Group A has a genuine choice, B is all short, C never short, D a singleton.
audit_src = next(''.join(c['source']) for c in d['cells'] if ''.join(c['source']).startswith('def choice_audit('))
exec(audit_src.split('def repeat_screen(')[0])
cases = pd.DataFrame({
    'game_id':[1,1,1,1,2,2,3], 'play_id':range(7), 'nfl_id':range(7),
    'possession_team':list('AABBCCD'), 'y30':[9,12,8,9,12,14,6],
    'Context':[9,13,9,10,12,14,6], 'Old':[13,9,9,10,12,14,6],
})
cases['Direction']=cases.Context
cases['y15']=cases.Old
for frame in [cases, cases.iloc[::-1]]:
    result=choice_audit(frame, 'fixture')
    assert list(result.index)==[(1,'A')]
    assert result.Context.iloc[0]==1 and result.Old.iloc[0]==0
print('Passed ranking checks on mixed, automatic, impossible and singleton groups.')
