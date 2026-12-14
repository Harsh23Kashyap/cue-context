from pathlib import Path
import hashlib,json,tempfile,shutil,subprocess
root=Path(__file__).resolve().parent
for f,h in json.loads((root/'FROZEN.json').read_text()).items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
for f,h in json.loads((root/'WEBSITE_RELEASE.json').read_text()).items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
subprocess.run(['python3','check.py'],cwd=root,check=True)
with tempfile.TemporaryDirectory() as d:
 shutil.copy(root/'run.py',d);subprocess.run(['python3','run.py'],cwd=d,check=True,stdout=subprocess.DEVNULL)
 for name in ['worlds.json','summary.json']:assert (Path(d)/'results'/name).read_bytes()==(root/'results'/name).read_bytes(),name
print('Protected scientific files, website manifest and fresh reproduction pass.')
