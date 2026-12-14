import sand3d as s3d

OUTER_SIDE = 355.6
WALL_THICKNESS = 12.7
FLOOR_THICKNESS = 12.7
WALL_HEIGHT = 101.6

tray = s3d.extrude("tray", s3d.rect(OUTER_SIDE, OUTER_SIDE), FLOOR_THICKNESS)
outer_half = OUTER_SIDE / 2
inner_side = OUTER_SIDE - 2 * WALL_THICKNESS
wall = s3d.extrude("wall", s3d.rect(OUTER_SIDE, WALL_THICKNESS), WALL_HEIGHT)
wall = s3d.at(wall, y=outer_half - WALL_THICKNESS / 2, z=FLOOR_THICKNESS)
walls = [wall, s3d.transform(s3d.copy(wall), rz=90), s3d.transform(s3d.copy(wall), rz=180), s3d.transform(s3d.copy(wall), rz=270)]
s3d.join(tray, walls)