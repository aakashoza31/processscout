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


def pocket_block(r=0.0, depth=10.0):
    b = s3d.box("pblock", 80, 60, 30)
    s3d.pocket(b, s3d.rect(30, 20, r=r), depth, on=b.face("top"))
    return b


def placed_pocket_block(r=1.0, depth=20.0):
    b = s3d.box("pblock", 80, 60, 30)
    prof = s3d.at(s3d.rect(30, 20, r=r), x=10)
    s3d.pocket(b, prof, depth, on=b.face("top"))
    return b


def drilled_block(d=6.6, depth=None):
    b = s3d.box("dblock", 80, 60, 50)
    s3d.hole(b, d, on=b.face("top"), depth=depth)
    return b


def stud(d=12, pitch=1.75):
    s = s3d.thread("stud", d, 40, pitch)
    s3d.material(s, "steel")
    return s


def open_slot_block():
    b = s3d.box("oblock", 40, 30, 50)
    s3d.pocket(b, s3d.rect(14, 32), 30, on=b.face("top"))     # runs out of both sides: no inside corner
    return b


def u_slot_block():
    b = s3d.box("ublock", 40, 30, 50)
    s3d.pocket(b, s3d.rect(14, 20), 30, on=b.face("top").move(y=10))   # open at one end: two corners
    return b


def block_with_thin_fin(fin_t=0.4):
    """A 80x60x30 block with one thin fin on top: the fin is a small share of the surface."""
    b = s3d.box("finblock", 80, 60, 30)
    f = s3d.at(s3d.box("fin", fin_t, 12, 10), z=30)
    s3d.join(b, f)
    s3d.material(b, "plastic")
    return b


def hollow_cylinder():
    """A solid of revolution with a sealed internal cavity: looks turnable, is not."""
    c = s3d.cylinder("hollowrod", 40, 80)
    s3d.shell(c, 5)
    s3d.material(c, "aluminium")
    return c
