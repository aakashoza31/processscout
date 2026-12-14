import sand3d as s3d
SIDE = 95.25
TOWER_MARGIN = 28.575
TOWER_WIDTH = SIDE - 2 * TOWER_MARGIN
FULL_HEIGHT = 304.8
LOWER_HEIGHT = FULL_HEIGHT - 209.55

solid = s3d.box("lower block", SIDE, SIDE, LOWER_HEIGHT)
solid = s3d.at(solid, x=0, y=0, z=0)
tower = s3d.box("corner tower", TOWER_MARGIN, TOWER_MARGIN, FULL_HEIGHT - LOWER_HEIGHT)
corner_frames = [s3d.Frame((x, y, LOWER_HEIGHT)) for x in (-SIDE / 2 + TOWER_MARGIN / 2, SIDE / 2 - TOWER_MARGIN / 2) for y in (-SIDE / 2 + TOWER_MARGIN / 2, SIDE / 2 - TOWER_MARGIN / 2)]
towers = s3d.at(tower, on=corner_frames)
solid = s3d.join(solid, towers)