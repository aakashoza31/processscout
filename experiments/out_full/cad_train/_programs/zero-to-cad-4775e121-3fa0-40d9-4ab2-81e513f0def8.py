import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 5.0
COLLAR_DIAMETER = 30.0
COLLAR_HEIGHT = 10.0
AXLE_DIAMETER = 12.0
HOLE_DIAMETER = 4.0
HOLE_CLEARANCE = 2.0
RIM_CHAMFER = 2.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 1.0

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, INNER_DIAMETER / 2 + HOLE_CLEARANCE), depth=THICKNESS)
rib_center_radius = INNER_DIAMETER / 2 + RIB_OFFSET + RIB_THICKNESS / 2
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, rib_center_radius), z=THICKNESS - RIB_HEIGHT)
s3d.join(base, ribs)
collar_straight_height = COLLAR_HEIGHT - RIM_CHAMFER
collar = s3d.at(s3d.cylinder("Collar", COLLAR_DIAMETER, collar_straight_height), z=THICKNESS)
rim = s3d.at(s3d.cone("Collar rim", COLLAR_DIAMETER, RIM_CHAMFER, d2=COLLAR_DIAMETER - 2 * RIM_CHAMFER), z=THICKNESS + collar_straight_height)
s3d.join(base, collar, rim)
s3d.hole(base, AXLE_DIAMETER, depth=THICKNESS + COLLAR_HEIGHT)