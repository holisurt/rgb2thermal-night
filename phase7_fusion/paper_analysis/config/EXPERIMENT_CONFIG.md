# Experiment configuration
## TherA, night-time configuration
- Full instruction: "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
- VLM: TherA-VLM (LLaVA-1.5-7B with the released LoRA), 4-bit NF4, fp16 compute, LoRA not merged.
- Sampler: DDIM, 100 steps, guidance 3.5 (text) and 1.5 (image), 480 x 480 output, resampled to 256 x 256.
- Initial latent: z_T = sqrt(abar_T) zbar + sqrt(1 - abar_T) eps at t = 991. zbar is the channel-wise mean latent of 517 night thermal images of the MSRS training split.
- Seed per image: run seed + CRC32(file name).
## ThermalGen
- L/2 flow model, Euler sampler, 20 steps, guidance 2, 256 x 256. Dataset style ids: MSRS 10, M3FD 7, KAIST 14, LLVIP 5. FMB uses 7 and 10.
- Seed per image: run seed + image index.
## Seeds
42 to 51. TherA, pixel average and fusion on LLVIP: 42 and 43.
## Metric details
- Hot regions: connected components of at least 15 pixels with value >= max(98.5th percentile, mean + 3 SD).
- Ring: 15 x 15 elliptical dilation minus the region. Bounding boxes (M3FD, KAIST, LLVIP): box enlarged by 7 pixels per side minus the box. Rings are cut at the image border. Objects with a ring under 5 pixels are skipped.
- Constant images (SD < 1e-6): r undefined, no hot regions. No image in the study is constant.
## Selection protocol
See `analysis/selection_baselines.py`. Splits: seed 0. `calibration_splits_seed0.npz` holds the 2,000 calibration masks (`<setting>|half`, `<setting>|20`, packed bits along axis 1) and the cluster names (`<setting>|units`).
