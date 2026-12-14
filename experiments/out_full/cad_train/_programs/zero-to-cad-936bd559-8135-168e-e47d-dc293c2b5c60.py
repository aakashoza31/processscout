import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 40
PLATE_THICKNESS = 10
FLANGE_RECESS = 2
POCKET_DEPTH = 2
POCKET_WIDTH = 5

pocket_top = PLATE_THICKNESS - FLANGE_RECESS
pocket_floor = pocket_top - POCKET_DEPTH
pocket_inner_radius = INNER_RADIUS - POCKET_WIDTH

result = s3d.revolve("RevolvedSolid", [
    (0, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, PLATE_THICKNESS),
    (INNER_RADIUS, PLATE_THICKNESS),
    (INNER_RADIUS, pocket_top),
    (pocket_inner_radius, pocket_top),
    (pocket_inner_radius, pocket_floor),
    (INNER_RADIUS, pocket_floor),
    (INNER_RADIUS, 0),
])