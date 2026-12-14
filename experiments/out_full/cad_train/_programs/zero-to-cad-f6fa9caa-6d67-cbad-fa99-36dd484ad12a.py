import sand3d as s3d
OUTER_DIAMETER = 60.0
HEIGHT = 15.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = WALL_THICKNESS + 0.2
MOUNT_HOLE_DIA = 5.0
CHAMFER_SIZE = 0.5
LUG_WIDTH = 12.0
LUG_LENGTH = 8.0
LUG_THICKNESS = 2.0
ring = s3d.cylinder("Ring", OUTER_DIAMETER, HEIGHT)
cavity = s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(ring, cavity)
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, HEIGHT)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, y=-SLOT_DEPTH / 2, z=-HEIGHT / 2)
s3d.cut(ring, slot)
s3d.hole(ring, MOUNT_HOLE_DIA, on=s3d.ring(4, OUTER_DIAMETER / 2 - WALL_THICKNESS - 2.0))
lug = s3d.box("Lug", LUG_WIDTH, LUG_LENGTH, LUG_THICKNESS)
s3d.chamfer(lug, CHAMFER_SIZE)
lug = s3d.at(lug, x=OUTER_DIAMETER / 2 - LUG_THICKNESS / 2, z=HEIGHT / 2, rz=45)
s3d.join(ring, lug)