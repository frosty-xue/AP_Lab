def evaluate_cell(cell):
    rows={x:{'x':x} for x in sorted(set(cell.domain))}; layers=[]
    for i,c in enumerate(cell.constraints,1):
        next_rows={}
        for x,env in rows.items():
            b=c.coordinate(env)
            if b is not None: next_rows[x]={**env,f'b{i}':b}
        rows=next_rows; layers.append(tuple(rows))
    return {'layers':layers,'selected':tuple(rows),'coordinates':list(rows.values())}
