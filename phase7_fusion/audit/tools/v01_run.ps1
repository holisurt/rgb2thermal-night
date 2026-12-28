# CP0+ V01: TG 256 -> PIL bicubic 480 (fuse.py F0, unchanged script) -> diag_eval_v2 at 256 (load_gray) vs TG native and old F0
$env:OMP_NUM_THREADS = '2'; $env:CUDA_VISIBLE_DEVICES = ''
$PY = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'; $K = 'W:\RGB2Thermal\P4\thera_pid_kit'; $MS = 'W:\RGB2Thermal\P4\C1\msrs'; $A = 'W:\RGB2Thermal\audit'
$TG = 'W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42'
Push-Location $K
& $PY fuse.py --tg $TG --method F0 --out "$A\v01_F0rep" --names-dir "$MS\rgb_night152" *> "$A\v01_fuse.log"
& $PY diag_eval_v2.py --gt "$MS\ir_all" --rgb "$MS\rgb_all" --manifest "$MS\manifest_night152.json" --pred "TG_bicubic480=$A\v01_F0rep" --pred "ThermalGen=$TG" --pred "F0_old=W:\RGB2Thermal\P4\P5\fusion\night152\F0" --pair TG_bicubic480:ThermalGen --pair TG_bicubic480:F0_old --no-kid --no-baselines --device cpu --size 256 --tol 2 --out "$A\v01_eval" *> "$A\v01_eval.log"
Pop-Location
& $PY -I -c "import numpy as np,sys;from PIL import Image;from pathlib import Path;a=Path(r'$A\v01_F0rep');b=Path(r'W:\RGB2Thermal\P4\P5\fusion\night152\F0');fs=sorted(a.glob('*.png'));d=[int(np.abs(np.asarray(Image.open(f),int)-np.asarray(Image.open(b/f.name),int)).max()) for f in fs];print('F0 re-made vs old F0 images: n',len(fs),'max|d|',max(d),'n_identical',sum(x==0 for x in d))" *> "$A\v01_cmp.log"
