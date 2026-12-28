## 5. Cơ chế đồng thuận mềm trên nhiều domain (C3; TEST_LOG #36)

**Cách đo.** Dùng đúng cách ghép blob của C1-CP2 (`cp3_mech.py`).
- Mỗi blob nóng của TG hoặc B′ (`hot_blobs_rule`) được gán vào một trong ba nhóm: **TG-only**, **B′-only**, **both** (hai nguồn có blob chạm nhau sau khi dilate 3 px).
- Mỗi blob được gán nhãn **thật** (chạm vùng nóng của GT) hoặc **giả**.
- Sau đó đo tỉ lệ blob còn sống trong ảnh R2.
- M3FD-N và KAIST-N bootstrap theo cụm cảnh; MSRS và FMB bootstrap theo ảnh.
