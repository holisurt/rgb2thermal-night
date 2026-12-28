"""CP0+ env probe: print versions of python/torch/numpy/PIL/cv2 (read-only)."""
import sys
print("python", sys.version.split()[0], sys.executable)
for name in ("torch", "numpy", "PIL", "cv2", "gdown"):
    try:
        m = __import__(name)
        extra = ""
        if name == "torch":
            extra = f" cuda_available={m.cuda.is_available()} cuda={m.version.cuda}"
        print(name, getattr(m, "__version__", "?") + extra)
    except Exception as e:  # noqa
        print(name, "ERR", repr(e)[:160])
