import sand3d as s3d

BASE_RADIUS = 40
TOP_RADIUS = 20
HEIGHT = 30
WALL_THICKNESS = 4
BOSS_RADIUS = 8
BOSS_HEIGHT = 12
INNER_FILLET = 2
OUTER_CHAMFER = 1.5
HOLE_DIAMETER = 6
HOLE_COUNT = 4
HOLE_OFFSET = BASE_RADIUS - 8
RIB_WIDTH = 6
RIB_THICKNESS = 3
RIB_HEIGHT = HEIGHT - 5
CLEARANCE = WALL_THICKNESS / 2
RIB_OVERLAP = RIB_THICKNESS / 10

bracket = s3d.cone("bracket", 2 * BASE_RADIUS, HEIGHT, d2=2 * TOP_RADIUS)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET))
# Unrotated rib centres: radius TOP_RADIUS - RIB_THICKNESS / 2, spaced every 45 degrees.
RIB_POINTS = [(18.5, 0), (13.08, 13.08), (0, 18.5), (-13.08, 13.08), (-18.5, 0), (-13.08, -13.08), (0, -18.5), (13.08, -13.08)]
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT + RIB_OVERLAP)
rib = s3d.at(rib, x=RIB_POINTS[0][0], y=RIB_POINTS[0][1], z=HEIGHT - RIB_OVERLAP)
ribs = [
    s3d.at(s3d.copy(rib), x=RIB_POINTS[1][0], y=RIB_POINTS[1][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[2][0], y=RIB_POINTS[2][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[3][0], y=RIB_POINTS[3][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[4][0], y=RIB_POINTS[4][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[5][0], y=RIB_POINTS[5][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[6][0], y=RIB_POINTS[6][1]),
    s3d.at(s3d.copy(rib), x=RIB_POINTS[7][0], y=RIB_POINTS[7][1]),
]
s3d.join(bracket, rib, ribs)