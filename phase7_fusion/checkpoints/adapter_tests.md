# adapter_tests (CP0+ D4)

Module: `audit\tools\eval_adapter.py`. Hot rule z > 0.25, objects >= 15 px at 256 px.

- T1/T2 MSRS_night152 person: GT-as-pred recall = 1.000 (n GT-hot = 295) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 MSRS_night152 vehicle: GT-as-pred recall = 1.000 (n GT-hot = 41) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 MSRS_night152 two_wheeler: GT-as-pred recall = 1.000 (n GT-hot = 5) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 FMB person: GT-as-pred recall = 1.000 (n GT-hot = 31) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 FMB vehicle: GT-as-pred recall = 1.000 (n GT-hot = 16) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 FMB two_wheeler: GT-as-pred recall = 1.000 (n GT-hot = 2) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 M3FD person: GT-as-pred recall = 1.000 (n GT-hot = 449) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 M3FD vehicle: GT-as-pred recall = 1.000 (n GT-hot = 151) -> PASS; constant recall = 0.000 -> PASS
- T1/T2 M3FD two_wheeler: GT-as-pred recall = 1.000 (n GT-hot = 25) -> PASS; constant recall = 0.000 -> PASS
- T3 synthetic (noise GT, +80 blob 14x14 inside lamp box): {'n_pred_blobs': 1, 'n_false': 1, 'n_false_on_lamp': 1} ; same blob, lamp box elsewhere: {'n_pred_blobs': 1, 'n_false': 1, 'n_false_on_lamp': 0} -> PASS
- T3b M3FD 01284: lamp area 333 px, z_GT(lamp) = 0.45; GT-as-pred {'n_pred_blobs': 0, 'n_false': 0, 'n_false_on_lamp': 0} -> GT+blob {'n_pred_blobs': 1, 'n_false': 1, 'n_false_on_lamp': 1} -> caught = True (if z_GT(lamp) > 0.25 the lamp is hot in GT, so the blob is a TRUE hot blob by EVAL-v1 and is correctly not counted)
- T3b FMB 00137: lamp area 38 px, z_GT(lamp) = -0.22; GT-as-pred {'n_pred_blobs': 0, 'n_false': 0, 'n_false_on_lamp': 0} -> GT+blob {'n_pred_blobs': 0, 'n_false': 0, 'n_false_on_lamp': 0} -> caught = False (if z_GT(lamp) > 0.25 the lamp is hot in GT, so the blob is a TRUE hot blob by EVAL-v1 and is correctly not counted)
- T3b FMB 00138: lamp area 111 px, z_GT(lamp) = 0.25; GT-as-pred {'n_pred_blobs': 0, 'n_false': 0, 'n_false_on_lamp': 0} -> GT+blob {'n_pred_blobs': 0, 'n_false': 0, 'n_false_on_lamp': 0} -> caught = False (if z_GT(lamp) > 0.25 the lamp is hot in GT, so the blob is a TRUE hot blob by EVAL-v1 and is correctly not counted)
- T4 MSRS night152 person: recall mask = 0.505 (n 295); bbox-from-mask = 0.540 (n 291); bias (bbox - mask) = +0.034
- T4 MSRS clean98 person: recall mask = 0.492 (n 181); bbox-from-mask = 0.531 (n 179); bias (bbox - mask) = +0.039
- T4 MSRS night152 vehicle: recall mask = 0.634 (n 41); bbox-from-mask = 0.723 (n 47); bias (bbox - mask) = +0.089
- T4 MSRS clean98 vehicle: recall mask = 0.618 (n 34); bbox-from-mask = 0.737 (n 38); bias (bbox - mask) = +0.119
- T4-ref person: adapter mask recall 0.505085 (n 295) vs p6_objects_v2 0.505085 (n 295) -> IDENTICAL
- T4-ref vehicle: adapter mask recall 0.634146 (n 41) vs p6_objects_v2 0.634146 (n 41) -> IDENTICAL


## Add-on: EVAL-v1 hot-blob threshold on GT (night, 256 px)

- MSRS_night152: n = 152; threshold > 255 (no blob possible): 0; GT with 0 hot blobs: 0; GT hot blobs/img median 8.0
- FMB: n = 38; threshold > 255 (no blob possible): 8; GT with 0 hot blobs: 21; GT hot blobs/img median 0.0
- M3FD: n = 255; threshold > 255 (no blob possible): 85; GT with 0 hot blobs: 161; GT hot blobs/img median 0.0
- T3b FMB 'caught = False': both FMB lamp images have mu + 3 sigma > 255 even after the +255 blob, so no predicted blob can exist; false_hot_on_lamp (and hot_frac / false_hot / hot_precision) is degenerate on such images.

## Kiểm bằng mắt: overlay nhãn (`figures/label_overlay.png`, 3 ảnh mỗi bộ)
- **FMB 00037:** đường viền person ôm đúng người đi bộ sáng (nóng) giữa đường.
- **FMB 00463:**
  - 3 person, 2 vehicle, 1 two_wheeler; viền khớp xe con, người và xe máy ở mép phải.
  - Xe con ở giữa không sáng hơn nền (nhiều xe đêm "lạnh"). Điều này khớp với tỉ lệ vehicle nóng thấp: FMB 16/72.
- **FMB 00900:**
  - Không có nhãn vật nào. Có một đèn đường sáng ở giữa ảnh nhưng không có nhãn Traffic light (4).
  - Lớp "lamp" (4) của FMB **không phủ đèn đường**; đèn đường nằm ở Pole (14).
- **M3FD 00329:** box person khớp người đi bộ.
- **M3FD 03927:** box xe buýt và xe con khớp vật.
- **M3FD 04099:** 3 box xe con khớp; xe tối hơn tường phía sau. Điều này khớp với tỉ lệ vehicle nóng thấp: M3FD 151/1111.
- **Kết luận:** nhãn được ánh xạ đúng chỗ. Không thấy lệch box/mask so với ảnh nhiệt ở 6 ảnh này.
