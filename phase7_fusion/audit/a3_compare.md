# A3a / A3c comparison

- A3a vs night152_hotprec: same image set = True; 243 numbers compared; max |diff| = 2.643e-09 (ThermalGen.lpips); PASS(<=1e-6) = True
- A3a vs fusion_region/step0_check: same image set = True; 243 numbers compared; max |diff| = 2.643e-09 (ThermalGen.lpips); PASS(<=1e-6) = True
- A3c: second run on 20 images (60 rows, 2160 cells): cells not bit-identical (string compare of CSV) = 0; PASS = True
