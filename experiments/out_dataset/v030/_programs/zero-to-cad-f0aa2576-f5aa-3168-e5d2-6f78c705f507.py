import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
CHAMFER_DIST = 0.5
V_CHANNEL_WIDTH = 30.0
V_CHANNEL_DEPTH = 6.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 10.0
HOLE_COLUMNS = 3
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
v_profile = s3d.poly([(-V_CHANNEL_WIDTH / 2, 0), (0, -V_CHANNEL_DEPTH), (V_CHANNEL_WIDTH / 2, 0)])
v_cutter = s3d.extrude("V channel cutter", v_profile, PLATE_THICKNESS + WALL_THICKNESS)
s3d.at(v_cutter, z=PLATE_THICKNESS - V_CHANNEL_DEPTH)
s3d.cut(plate, v_cutter)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, 1, HOLE_SPACING))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_HEIGHT, on=plate.face("top"))