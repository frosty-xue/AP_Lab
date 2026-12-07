import pytest
from ui.api import dispatch

def test_detect_api():
    r=dispatch('/api/detect',{'n':10,'k':3,'values':[1,2,3]});assert r['count']==1 and r['marked']==[1,2,3]

def test_solve_api():
    r=dispatch('/api/solve',{'n':10,'k':3,'algorithm':'Backtracking'});assert r['objective']==5 and r['gap']==0

def test_cell_api():
    r=dispatch('/api/cell',{'n':10,'layers':[{'expression':'1/2*x','center':'0','width':'0'}]});assert r['selected']==(2,4,6,8,10)

def test_invalid_input():
    with pytest.raises(ValueError):dispatch('/api/detect',{'n':10,'values':[11]})
    with pytest.raises(ValueError):dispatch('/api/detect',{'n':0,'values':[]})
