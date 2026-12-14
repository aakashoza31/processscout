import sand3d as s3d

TOTAL_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_HEIGHT = 20.0
TOP_WIDTH = 60.0
TOP_HEIGHT = 40.0
SEGMENT_COUNT = 6
WALL_THICKNESS = 3.0
CHAMFER_DIST = 0.3
HOLE_DIAMETER = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = TOTAL_LENGTH * 0.6

outer = s3d.loft("Outer",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0),
    s3d.at(s3d.rect((BASE_WIDTH + TOP_WIDTH) / 2, (BASE_HEIGHT + TOP_HEIGHT) / 2), z=TOTAL_LENGTH / 2),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=TOTAL_LENGTH))
inner = s3d.loft("Cavity",
    s3d.at(s3d.rect(BASE_WIDTH - 2 * WALL_THICKNESS, BASE_HEIGHT - 2 * WALL_THICKNESS), z=-CHAMFER_DIST * 2),
    s3d.at(s3d.rect((BASE_WIDTH + TOP_WIDTH) / 2 - 2 * WALL_THICKNESS, (BASE_HEIGHT + TOP_HEIGHT) / 2 - 2 * WALL_THICKNESS), z=TOTAL_LENGTH / 2),
    s3d.at(s3d.rect(TOP_WIDTH - 2 * WALL_THICKNESS, TOP_HEIGHT - 2 * WALL_THICKNESS), z=TOTAL_LENGTH + CHAMFER_DIST * 2))
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=[s3d.Frame((0, 0, TOTAL_LENGTH * 0.25), normal=(1, 0, 0)), s3d.Frame((0, 0, TOTAL_LENGTH * 0.55), normal=(1, 0, 0))])
s3d.chamfer(outer, CHAMFER_DIST, edges="all", angle=20)
rib = s3d.box("Internal rib", RIB_THICKNESS, TOP_HEIGHT * 0.8, RIB_HEIGHT)
rib = s3d.at(rib, x=(BASE_WIDTH - RIB_THICKNESS) / 2, z=RIB_HEIGHT - RIB_HEIGHT / 2)
s3d.join(outer, rib)