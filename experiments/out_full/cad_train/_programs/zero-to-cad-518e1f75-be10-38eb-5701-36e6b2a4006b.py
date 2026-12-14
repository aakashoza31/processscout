import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("enclosure", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), OUTER_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")
cavity = s3d.at(s3d.box("cavity", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), z=-WALL_THICKNESS)
s3d.cut(body, cavity)
rib_cut_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
left_rib = s3d.at(s3d.box("left rib recess", RIB_HEIGHT + WALL_THICKNESS, RIB_THICKNESS, rib_cut_height), x=-OUTER_LENGTH / 2, z=WALL_THICKNESS)
s3d.cut(body, left_rib)