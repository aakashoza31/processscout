import sand3d as s3d

DISK_OUTER_RADIUS = 45
DISK_THICKNESS = 5
CENTRAL_BORE_DIAMETER = 6
CLEARANCE_HOLE_DIAMETER = 4.5
HOLE_SPACING = 15
HOLE_GRID_X = 5
HOLE_GRID_Y = 5
CHAMFER = 0.5
BOSS_RADIUS = 10
BOSS_HEIGHT = 2
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
POCKET_DEPTH = 2
RIB_WIDTH = 4
RIB_THICKNESS = 2

plate = s3d.at(s3d.cylinder("disk", DISK_OUTER_RADIUS * 2, DISK_THICKNESS), z=DISK_BOSS_OFFSET if False else 4)
s3d.hole(plate, CENTRAL_BORE_DIAMETER)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_X, HOLE_GRID_Y, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(plate, CHAMFER, edges="top", angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=2)
s3d.join(plate, boss)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("bottom"))
rib_length = DISK_OUTER_RADIUS * 2
rib_x = s3d.at(s3d.box("rib x", RIB_WIDTH, rib_length, RIB_THICKNESS), z=0)
rib_y = s3d.at(s3d.box("rib y", rib_length, RIB_WIDTH, RIB_THICKNESS), z=0)
s3d.join(plate, rib_x, rib_y)