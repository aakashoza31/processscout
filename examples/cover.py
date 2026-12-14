"""Tutorial 3: a plastic cover, to compare processes, materials and cost by volume.

    processscout check examples/cover.py cover --qty 10000
"""
import sand3d as s3d


def cover(w=90, d=60, h=25, wall=2.0, draft=1.5):
    """A shelled cover with drafted sides, open at the bottom."""
    c = s3d.extrude("cover", s3d.rect(w, d, r=6), h, taper=draft)
    s3d.shell(c, wall, open="bottom")
    s3d.material(c, "plastic")
    return c
