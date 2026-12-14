"""Tutorial 1: a milled aluminium mounting block with two small design problems.

    processscout check examples/bracket.py mounting_block
"""
import sand3d as s3d


def mounting_block(w=80, d=60, h=30, bore=14.2, pocket_r=0.0, pocket_depth=20):
    """A block with a bored hole and a pocket. Two problems are left in on purpose:
    a 14.2 mm hole (not a stock drill size) and a pocket with sharp inside corners."""
    b = s3d.box("block", w, d, h)
    s3d.hole(b, bore, on=s3d.Frame((-25, 0, h)))
    s3d.pocket(b, s3d.at(s3d.rect(30, 20, r=pocket_r), x=10), pocket_depth, on=b.face("top"))
    s3d.material(b, "aluminium")
    return b
