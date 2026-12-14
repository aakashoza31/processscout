import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
GUSSET_HEIGHT = 30.0
GUSSET_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_PROTRUSION = 6.0
RIB_SPACING = 6.0
RIB_COUNT = 4
CHAMFER_SIZE = 0.8
SCREW_HOLE_DIAMETER = 4.0
SCREW_HEAD_DIAMETER = 7.5
SCREW_HEAD_ANGLE = 55.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_SPACING = 60.0

plate = s3d.at(s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS), y=-5)
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (GUSSET_THICKNESS, 0), (0, GUSSET_HEIGHT)]), BRACKET_THICKNESS)
gusset = s3d.at(gusset, y=-5)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, BRACKET_THICKNESS), RIB_PROTRUSION), x=GUSSET_THICKNESS, on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(y=7))
s3d.join(plate, gusset, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=1.0)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=-5))