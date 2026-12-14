import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_MARGIN = 10.0
RIB_MARGIN = 5.0
RIB_SPACING = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 8.0
TOP_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.5
SIDE_RECT_OFFSET = 8.0
SIDE_RECT_WIDTH = 6.0
SIDE_RECT_HEIGHT = 20.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER, edges="side")
ribs = s3d.at(
    s3d.extrude("rib", s3d.rect(PLATE_LENGTH - 2 * RIB_MARGIN, RIB_THICKNESS), RIB_HEIGHT),
    on=s3d.grid(1, 5, 0, RIB_SPACING).move(y=-1),
)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.fillet(boss, TOP_FILLET_RADIUS, edges="top")
s3d.join(plate, ribs, boss)