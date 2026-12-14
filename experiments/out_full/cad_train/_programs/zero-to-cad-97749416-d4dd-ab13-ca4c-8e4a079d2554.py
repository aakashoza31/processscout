import sand3d as s3d

BASE_LENGTH = 60
BASE_HEIGHT = 20
EXTRUDE_THICKNESS = 8
RIB_WIDTH = 12
RIB_LENGTH = BASE_LENGTH - 10
RIB_HEIGHT = 6
GROOVE_WIDTH = 8
GROOVE_DEPTH = 3
GROOVE_OFFSET_FROM_SIDE = 4
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4
HOLE_SPACING = 30

base = s3d.box("Base", BASE_LENGTH, EXTRUDE_THICKNESS, BASE_HEIGHT)
s3d.at(base, y=-EXTRUDE_THICKNESS / 2 + 1, z=15)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), y=4, z=0)
s3d.join(base, rib)
groove_x = BASE_LENGTH / 2 - GROOVE_OFFSET_FROM_SIDE - GROOVE_WIDTH / 2
groove = s3d.at(s3d.box("Groove cutter", GROOVE_WIDTH, GROOVE_DEPTH, BASE_HEIGHT + 2 * FILLET_RADIUS), x=groove_x, y=0.5, z=25)
s3d.cut(base, groove)
hole_frames = [s3d.Frame(( -HOLE_SPACING / 2, -3, 25), normal=(0, 1, 0)), s3d.Frame((HOLE_SPACING / 2, -3, 25), normal=(0, 1, 0))]
s3d.hole(base, HOLE_DIAMETER, depth=EXTRUDE_THICKNESS + 2 * FILLET_RADIUS, on=hole_frames)