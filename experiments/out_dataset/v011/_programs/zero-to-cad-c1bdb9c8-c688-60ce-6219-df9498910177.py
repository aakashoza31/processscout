import sand3d as s3d

CORNER_LENGTH = 60
CORNER_WIDTH = 20
CORNER_THICKNESS = 5
INNER_WIDTH = CORNER_WIDTH - 2 * CORNER_THICKNESS
SLOT_WIDTH = 4
CLEARANCE_HOLE_DIAMETER = 8
CHAMFER_SIZE = 1

horizontal = s3d.box("horizontal", CORNER_LENGTH, CORNER_WIDTH, CORNER_WIDTH)
vertical = s3d.at(s3d.box("vertical", CORNER_WIDTH, CORNER_WIDTH, CORNER_LENGTH), x=20, z=10)
outer = s3d.join(horizontal, vertical)
inner_h = s3d.box("inner horizontal", CORNER_LENGTH, INNER_WIDTH, INNER_WIDTH)
inner_v = s3d.at(s3d.box("inner vertical", INNER_WIDTH, INNER_WIDTH, CORNER_LENGTH), x=20, z=10)
inner = s3d.join(inner_h, inner_v)
s3d.cut(outer, inner)
slot = s3d.at(s3d.box("slot cutter", CORNER_THICKNESS * 2, SLOT_WIDTH, INNER_WIDTH), x=25, z=30)
s3d.cut(outer, slot)
s3d.hole(outer, CLEARANCE_HOLE_DIAMETER, on=s3d.Frame((0, 0, 10), normal=(0, 1, 0)))
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")