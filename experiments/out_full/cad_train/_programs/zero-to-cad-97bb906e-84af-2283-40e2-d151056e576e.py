import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 60
WALL_THICKNESS = 3
MATERIAL_THICKNESS = 3
OPENING_WIDTH = 30
OPENING_HEIGHT = 40
CHAMFER_SIZE = 0.5
LATCH_WIDTH = 10
LATCH_HEIGHT = 15
RIB_WIDTH = 5

opening_bottom = OUTER_HEIGHT / 2 - WALL_THICKNESS / 2 - OPENING_HEIGHT / 2
plate_profile = s3d.poly([
    (-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2),
    (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2),
    (OUTER_WIDTH / 2, OUTER_HEIGHT / 2),
    (OPENING_WIDTH / 2, OUTER_HEIGHT / 2),
    (OPENING_WIDTH / 2, opening_bottom),
    (RIB_WIDTH / 2, opening_bottom),
    (RIB_WIDTH / 2, OUTER_HEIGHT / 2),
    (-RIB_WIDTH / 2, OUTER_HEIGHT / 2),
    (-RIB_WIDTH / 2, opening_bottom),
    (-OPENING_WIDTH / 2, opening_bottom),
    (-OPENING_WIDTH / 2, OUTER_HEIGHT / 2),
    (-OUTER_WIDTH / 2, OUTER_HEIGHT / 2),
], chamfer=CHAMFER_SIZE)
plate = s3d.extrude("Plate", plate_profile, MATERIAL_THICKNESS)
