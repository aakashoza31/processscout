import sand3d as s3d

HEX_DIAMETER = 60.0
BASE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 10.0
COUNTERSINK_HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_DEPTH = 2.0
CHAMFER_DISTANCE = 0.8
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0

base = s3d.extrude("part", s3d.polygon(6, HEX_DIAMETER), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
ring_frames = s3d.ring(6, HEX_DIAMETER / 2 * 0.7)
s3d.hole(base, COUNTERSINK_HOLE_DIAMETER, on=ring_frames, csk=(COUNTERSINK_DIAMETER, 90))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(2, 2, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, BASE_THICKNESS), y=HEX_DIAMETER / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)