import sand3d as s3d
PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
EDGE_RADIUS = 5
EDGE_CHAMFER = 0.5
BLIND_HOLE_DIA = 5
BLIND_HOLE_DEPTH = 3
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 20
HOLE_ROWS = 3
HOLE_COLS = 4
BOSS_DIA = 15
BOSS_HEIGHT = 2
RIB_THICKNESS = 2
RIB_HEIGHT = 3
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_DEPTH = 4.5
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_RADIUS), PLATE_THICKNESS)
ribs = s3d.at(s3d.box("BottomRib", PLATE_LENGTH, RIB_THICKNESS, RIB_HEIGHT), z=-RIB_HEIGHT)
rib_side = s3d.at(s3d.box("SideRib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(plate, ribs, rib_side)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=PLATE_THICKNESS))
corner_x = PLATE_LENGTH / 2 - EDGE_CHAMFER - 5
corner_y = PLATE_WIDTH / 2 - EDGE_CHAMFER - 5
mounts = s3d.grid(2, 2, 2 * corner_x, 2 * corner_y).move(z=PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, depth=MOUNT_HOLE_DEPTH, on=mounts)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, EDGE_CHAMFER, angle=1)