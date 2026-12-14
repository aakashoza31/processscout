import sand3d as s3d

BASE_WIDTH = 70.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 8.0
CORNER_RADIUS = 4.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 30.0
SLOT_DEPTH = 4.0
RIB_THICKNESS = 3.0
RIB_LENGTH = 45.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_CBORE_DIAMETER = 8.0
HOLE_CBORE_DEPTH = 3.0
HOLE_PATTERN_RADIUS = 20.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rib = s3d.box("side rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT)
ribs = [s3d.at(s3d.copy(rib), x=x, z=0) for x in (-BASE_WIDTH / 2 - RIB_THICKNESS / 2, BASE_WIDTH / 2 + RIB_THICKNESS / 2)]
s3d.delete(rib)
s3d.join(base, ribs)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=SLOT_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, HOLE_PATTERN_RADIUS), cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))