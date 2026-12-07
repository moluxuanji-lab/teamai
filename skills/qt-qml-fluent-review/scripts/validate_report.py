#!/usr/bin/env python3
"""Report consistency gate only; does not run Qt or judge images."""
import argparse, json, sys
from pathlib import Path

EXPECTED = {'D19', 'Q03', 'D11', 'D15', 'D18', 'Q10', 'Q09', 'D01', 'Q07', 'Q06', 'D02', 'D07', 'D17', 'D14', 'D05', 'D08', 'D13', 'D06', 'D12', 'D16', 'Q01', 'D04', 'D03', 'D09', 'Q02', 'Q04', 'Q08', 'D10', 'Q05'}

def validate(path):
    errors=[]
    report=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(report,dict): return ['report must be an object']
    for field in ('project','build_id','qt_version','environment','scope','matrix_summary'):
        if not isinstance(report.get(field),str) or not report[field].strip(): errors.append('missing '+field)
    checks=report.get('checks',[])
    if not isinstance(checks,list): return errors+['checks must be a list']
    seen=set()
    for item in checks:
        if not isinstance(item,dict): errors.append('invalid check'); continue
        id=item.get('id'); status=item.get('status')
        if not isinstance(id,str) or id not in EXPECTED or id in seen: errors.append('unexpected/duplicate ID: '+str(id)); continue
        seen.add(id)
        if status=='NOT_APPLICABLE':
            if not isinstance(item.get('reason'),str) or not item['reason'].strip(): errors.append(id+': missing N/A reason')
        elif status=='PASS':
            if id=='D19':
                touch=item.get('touch_evidence')
                if not isinstance(touch,dict) or touch.get('input')!='physical_touch':
                    errors.append(id+': physical touch evidence required')
                elif any(not isinstance(touch.get(k),str) or not touch[k].strip()
                         for k in ('device_model','windows_build','display_setup')):
                    errors.append(id+': missing touch device or display metadata')
            evidence=item.get('evidence')
            if not isinstance(evidence,list) or not evidence: errors.append(id+': no evidence'); continue
            for rel in evidence:
                if not isinstance(rel,str) or not rel or Path(rel).is_absolute(): errors.append(id+': invalid evidence path'); continue
                p=(path.parent/rel).resolve()
                if not p.is_relative_to(path.parent.resolve()) or not p.is_file() or p.stat().st_size==0: errors.append(id+': evidence missing/empty/outside report: '+rel)
        else: errors.append(id+': gate blocked ('+str(status)+')')
    errors.extend('missing check '+i for i in sorted(EXPECTED-seen))
    if not any(isinstance(i,dict) and i.get('status')=='PASS' for i in checks): errors.append('no passing checks')
    issues=report.get('open_issues')
    if not isinstance(issues,list) or issues: errors.append('open_issues must be an empty list for pass')
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('report',type=Path); args=p.parse_args()
    try: errors=validate(args.report)
    except (OSError, ValueError, TypeError) as e: errors=[str(e)]
    if errors:
        print('BLOCKED'); print('\n'.join(errors)); return 1
    print('REPORT STRUCTURE PASS — evidence content and actual UI must still be reviewed.'); return 0
if __name__=='__main__': sys.exit(main())
