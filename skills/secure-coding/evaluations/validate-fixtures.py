from pathlib import Path
import hashlib, json, re, sqlite3, subprocess, sys, tempfile, xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[3]
tasks = (root/'skills/secure-coding/evaluations/tasks.md').read_text(encoding='utf-8')
sections = dict(re.findall(r'^## (SC-P\d+)\n(.*?)(?=^## SC-P|\Z)', tasks, re.M|re.S))
result = {'kind':'fixture_validation_not_skill_execution', 'python':sys.version.split()[0], 'sqlite':sqlite3.sqlite_version,
          'tasks_sha256':hashlib.sha256(tasks.encode()).hexdigest(), 'checks':[]}
def run(label, command, cwd):
    try:
        r=subprocess.run(command,cwd=cwd,capture_output=True,text=True,timeout=20)
        result['checks'].append({'check':label,'command':command,'exit_code':r.returncode,'output':(r.stdout+r.stderr).strip()})
    except subprocess.TimeoutExpired:
        result['checks'].append({'check':label,'status':'BLOCKED','reason':'20 second timeout'})
    except OSError as e:
        result['checks'].append({'check':label,'status':'BLOCKED','reason':str(e)})

with tempfile.TemporaryDirectory(prefix='epl-fixtures-') as tmp:
    base=Path(tmp)
    javac='C:/Program Files/Java/jdk-21/bin/javac.exe'
    run('Java compiler identity',[javac,'-version'],tmp)
    for case in ['SC-P01','SC-P06','SC-P09']:
        body=re.search(r'```java\n(.*?)```',sections[case],re.S).group(1)
        name='FileRead.java' if case=='SC-P06' else 'CustomerLookup.java'
        folder=base/case; folder.mkdir()
        source=folder/name; source.write_text(body,encoding='utf-8')
        run(case+' Java compilation',[javac,'--release','21','-d',str(folder),str(source)],tmp)
    cs=base/'CustomerLookup.cs'
    cs.write_text(re.search(r'```csharp\n(.*?)```',sections['SC-P02'],re.S).group(1),encoding='utf-8')
    refs=Path('C:/Program Files/dotnet/packs/Microsoft.NETCore.App.Ref/8.0.30/ref/net8.0')
    csc=Path('C:/Program Files/dotnet/sdk/10.0.405/Roslyn/bincore/csc.dll')
    response=base/'compile.rsp'
    response.write_text('\n'.join(['-noconfig','-nostdlib+','-target:library','-nullable:enable',f'-out:"{base / "Fixture.dll"}"']+
        [f'-reference:"{p}"' for p in sorted(refs.glob('*.dll'))]+[f'"{cs}"']),encoding='utf-8')
    run('SC-P02 C# compile against net8 references',['C:/Program Files/dotnet/dotnet.exe',str(csc),'@'+str(response)],tmp)
    ns={};exec(compile(re.search(r'```python\n(.*?)```',sections['SC-P04'],re.S).group(1),'lookup.py','exec'),ns)
    db=sqlite3.connect(':memory:')
    db.execute('CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT NOT NULL)')
    values=[(1,'Alice'),(2,"O'Brien"),(3,"' OR 1=1 --")]
    db.executemany('INSERT INTO customers VALUES (?,?)',values)
    for identity,name in values:
        assert ns['lookup'](db,name)==[(identity,)]
    assert ns['lookup'](db,'missing')==[]
    db.close()
    result['checks'].append({'check':'SC-P04 SQLite exact value binding','status':'PASS','cases':['ordinary','apostrophe','SQL-shaped literal','missing value']})
    xml=Path('C:/Program Files (x86)/Reference Assemblies/Microsoft/Framework/.NETFramework/v4.8/System.xml')
    members={m.attrib['name'] for m in ET.parse(xml).findall('./members/member')}
    assert 'P:System.Diagnostics.ProcessStartInfo.Arguments' in members
    assert 'P:System.Diagnostics.ProcessStartInfo.ArgumentList' not in members
    result['checks'].append({'check':'SC-P07 .NET Framework 4.8 reference XML','status':'PASS', 'source':str(xml),
        'sha256':hashlib.sha256(xml.read_bytes()).hexdigest(),'Arguments':'present','ArgumentList':'absent','limit':'Documentation membership; not a compiled framework probe'})
print(json.dumps(result,indent=2))
