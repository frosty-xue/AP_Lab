"""Run actual experiments, export JSON and CSV. Run as a module from project root."""
import csv,json,platform,sys
from datetime import datetime,timezone
from pathlib import Path
from aplab.services.experiment_service import solver_benchmark,density_benchmark,set_experiment
from aplab.density.budget import DensityConfig

if __name__=='__main__':
    root=Path(__file__).parent/'results'; root.mkdir(exist_ok=True)
    result={'metadata':{'date':datetime.now(timezone.utc).isoformat(),'python':sys.version,'platform':platform.platform(),'seed':42,'solver_time_limit_seconds':0.5,'density_budget':120,'note':'真实单次运行。DEPENDENCY_MISSING 表示未安装求解器，未测量；时间随环境变化。'},'solvers':solver_benchmark([10,15,20,30,50],[3,4,5],['Brute Force','Backtracking','Greedy','CP-SAT'],.5),'density':[r for n in (27,81,243) for r in density_benchmark(n,DensityConfig(evaluation_budget=120))],'sets':set_experiment([10,27,81,243,729,2187])}
    (root/'benchmark.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
    for name in ('solvers','density','sets'):
        rows=result[name]; fields=list(dict.fromkeys(k for row in rows for k in row))
        with (root/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fields);w.writeheader();w.writerows(rows)
    print('已保存实际实验结果：',root)
