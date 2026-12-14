"""Primitive parts with known answers, for verification tests."""
import sand3d as s3d


def shelled_box(t=2.0):
    b = s3d.box("box", 60, 40, 30)
    s3d.shell(b, t, open="top")
    return b


def tapered_block(draft=3.0):
    return s3d.extrude("block", s3d.rect(50, 50), 40, taper=draft)


def plain_block():
    return s3d.box("block", 50, 50, 40)


def cylinder():
    return s3d.cylinder("rod", 30, 100)


def plate(t=4.0):
    p = s3d.extrude("plate", s3d.rect(100, 60, r=5), t)
    s3d.hole(p, 8, on=s3d.grid(2, 1, 60, 0))
    return p


def enclosed_void():
    b = s3d.box("solid", 40, 40, 40)
    s3d.shell(b, 5)
    return b
