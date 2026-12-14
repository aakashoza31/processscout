import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
WALL_THICKNESS = 4.0
CORNER_RADIUS = 2.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
COUNTER_HOLE_DIAMETER = 10.0
COUNTER_ANGLE = 82.0
CHAMFER_SIZE = 0.5
HOLE_OFFSET = WALL_THICKNESS + 5.0

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
base = s3d.cut(base, s3d.at(s3d.extrude("base opening", s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), PLATE_THICKNESS), z=0))
rib = s3d.extrude("raised rim", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), RIB_HEIGHT)
rib = s3d.cut(rib, s3d.at(s3d.extrude("rim opening", s3d.rect(OUTER_WIDTH - 2 * RIB_WIDTH, OUTER_HEIGHT - 2 * RIB_WIDTH), RIB_HEIGHT), z=0))
rib = s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
rib = s3d.at(rib, z=PLATE_THICKNESS)
result = s3d.join(base, rib)