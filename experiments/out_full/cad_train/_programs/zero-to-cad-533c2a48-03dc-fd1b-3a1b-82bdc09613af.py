import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 5.0
INNER_CUT_RADIUS = 8.0
CYL_RADIUS = 12.0
CYL_HEIGHT = 10.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 12.0
COUNTERSINK_ANGLE = 90.0
HOLE_ROWS = 2
HOLE_COLUMNS = 5
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 20.0
RIB_THICKNESS = 3.0
RIB_PROTRUSION = 8.0
RIB_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
s3d.hole(base, INNER_CUT_RADIUS * 2)
boss = s3d.at(s3d.cylinder("boss", CYL_RADIUS * 2, CYL_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, boss)
rib = s3d.box("rib", RIB_THICKNESS, RIB_PROTRUSION, BLOCK_HEIGHT - 2 * WALL_THICKNESS)
rib_a = s3d.at(rib, x=-(BLOCK_LENGTH / 2 - RIB_OFFSET), y=-(BLOCK_WIDTH / 2 + RIB_PROTRUSION / 2), z=BLOCK_HEIGHT / 2)
rib_b = s3d.at(s3d.copy(rib), x=BLOCK_LENGTH / 2 - RIB_OFFSET, y=BLOCK_WIDTH / 2 + RIB_PROTRUSION / 2, z=BLOCK_HEIGHT / 2)
s3d.join(base, rib_a, rib_b)
hole_frames = [(-32.5, -15), (-17.5, -15), (12.5, -15), (27.5, -15), (-32.5, 5), (-17.5, 5), (27.5, 5)]
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)
