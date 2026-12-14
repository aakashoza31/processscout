import sand3d as s3d
WIDTH = 60.0
DEPTH = 20.0
HEIGHT = 8.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH_TOP = 20.0
SLOT_WIDTH_BASE = 12.0
SLOT_DEPTH = 14.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 4.0
base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
slot = s3d.extrude("slot", s3d.poly([(-SLOT_WIDTH_TOP / 2, 0), (SLOT_WIDTH_TOP / 2, 0), (SLOT_WIDTH_BASE / 2, -SLOT_DEPTH), (-SLOT_WIDTH_BASE / 2, -SLOT_DEPTH)]), DEPTH + 2)
slot = s3d.at(slot, rx=90, y=DEPTH / 2 + 1, z=HEIGHT / 2)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((-15, -DEPTH / 2, HEIGHT / 2), normal=(0, -1, 0)), s3d.Frame((15, -DEPTH / 2, HEIGHT / 2), normal=(0, -1, 0))])