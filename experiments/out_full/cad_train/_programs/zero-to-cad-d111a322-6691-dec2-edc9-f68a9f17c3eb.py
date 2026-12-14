import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 40.0
THICKNESS = 20.0
HOLE_DIAMETER = 4.2
HOLE_DEPTH = 8.0
CHAMFER_DISTANCE = 5.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0

part = s3d.extrude("L_profile", s3d.poly([(-20, -20), (20, -20), (20, 0), (0, 0), (0, 20), (-20, 20)]), LEG_LENGTH)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="all")
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top").move(y=10))
slot = s3d.box("slot_cutter", SLOT_WIDTH, THICKNESS + CHAMFER_DISTANCE, SLOT_LENGTH)
slot = s3d.at(slot, x=-10, y=-7.5, z=25)
s3d.cut(part, slot)