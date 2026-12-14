import sand3d as s3d

VERTICAL_LEG_LENGTH = 70.0
HORIZONTAL_LEG_LENGTH = 70.0
THICKNESS = 8.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 8.0
RIB_HEIGHT = 8.0
HOLE_CLEARANCE = 5.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 2.0
EDGE_CLEARANCE = 5.0
CHAMFER_SIZE = 2.0

base_profile = s3d.poly([(-35, -35), (35, -35), (35, -27), (-27, -27), (-27, 35), (-35, 35)], chamfer=CHAMFER_SIZE)
base = s3d.extrude("Base", base_profile, THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-31, y=-31, z=THICKNESS)
s3d.join(base, rib)
hole_frames = s3d.grid(5, 1, (VERTICAL_LEG_LENGTH - 2 * EDGE_CLEARANCE) / 4).move(x=-30, y=-35, z=THICKNESS / 2).turn(rx=-90)
s3d.hole(base, HOLE_CLEARANCE, on=hole_frames, depth=THICKNESS + HOLE_DEPTH)