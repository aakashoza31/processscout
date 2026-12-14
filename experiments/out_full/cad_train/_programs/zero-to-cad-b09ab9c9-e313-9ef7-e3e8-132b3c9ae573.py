import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 10.0
RIB_WIDTH = 15.0
RIB_HEIGHT = 5.0
CHAMFER_SIZE = 0.3
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 5.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 4.0
HOLE_Y = 0.0

base = s3d.at(s3d.box("Bracket", WIDTH, THICKNESS, LENGTH), z=0)
rib = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, LENGTH), x=THICKNESS / 2 + RIB_HEIGHT / 2, z=-LENGTH / 2)
s3d.join(base, rib)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, THICKNESS / 2 + 2.0, SLOT_HEIGHT), y=THICKNESS / 2 - (THICKNESS / 2 + 2.0) / 2, z=LENGTH / 2 - SLOT_HEIGHT / 2)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")