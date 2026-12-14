import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
WEB_HEIGHT = 30.0
BEARING_RADIUS = 30.0
BEARING_CLEARANCE = 0.5
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 8.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
RIB_THICKNESS = 1.5
RIB_WIDTH = 2.0
RIB_HEIGHT = 8.0
FILLET_RADIUS = 2.0
RIB_COUNT = 12

radial_offset = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
cavity_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
cavity_height = WEB_HEIGHT - 2 * WALL_THICKNESS

part = s3d.cylinder("Part", OUTER_DIAMETER, WEB_HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top")
s3d.cut(part, s3d.at(s3d.cylinder("Cavity", 2 * cavity_radius, cavity_height), z=WALL_THICKNESS))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=WEB_HEIGHT)
s3d.join(part, s3d.at(ribs, on=s3d.ring(RIB_COUNT, radial_offset)))
s3d.hole(part, HOLE_DIAMETER, depth=WEB_HEIGHT, on=s3d.ring(HOLE_COUNT, radial_offset))