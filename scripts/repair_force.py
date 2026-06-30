import shutil,os,traceback
p='model/cattle_model.h5'
bak='model/cattle_model.h5.bak2'
fixed='model/cattle_model_fixed2.h5'
if not os.path.exists(p):
    print('model file not found:', p); raise SystemExit(1)
if not os.path.exists(bak):
    shutil.copy2(p,bak); print('backup created ->', bak)
with open(p,'rb') as f:
    data=f.read()
print('first12 hex:', data[:12].hex())
if data[:3]==b'\xef\xbf\xbd':
    print('leading replacement bytes found; forcing repair')
    new = b'\x89' + data[3:]
    with open(fixed,'wb') as f2:
        f2.write(new)
    print('wrote fixed file ->', fixed)
    try:
        import h5py
        f=h5py.File(fixed,'r')
        print('opened fixed file, keys=', list(f.keys()))
        f.close()
    except Exception:
        traceback.print_exc()
else:
    print('leading bytes do not match EF BF BD; abort')
