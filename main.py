# honest-excuse-20261214: one confession for a missed deadline, exactly as written.
# The work existed; only the sending of it was lost to the performance of still working.
import os as _hx_os

_HX_LINE = "Honestly, it was done on Tuesday; I spent Wednesday and Thursday making it look like it had taken until Friday, got so committed to the performance I forgot it was supposed to end, and remembered at 4:47 today with final_v9 still unsent in my drafts, untouched since Tuesday."


def _hx_write_entry():
    _hx_dir = _hx_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _hx_os.makedirs(_hx_dir, exist_ok=True)
    with open(_hx_os.path.join(_hx_dir, "entry.txt"), "w", encoding="utf-8") as _hx_fh:
        _hx_fh.write(_HX_LINE)


_hx_write_entry()
