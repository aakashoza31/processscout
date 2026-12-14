import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 8.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 12.0
POCKET_DEPTH = 1.5
BOSS_HEIGHT = 1.2
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 40.0
RIB_OFFSET = 5.0

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.shell(panel, WALL_THICKNESS)
s3d.pocket(panel, s3d.circle(BOSS_DIAMETER), depth=POCKET_DEPTH, on=panel.face("top"))
boss = s3d.cylinder("Mounting boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PANEL_THICKNESS - POCKET_DEPTH)
s3d.join(panel, boss)
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * MOUNT_HOLE_OFFSET_X, PANEL_HEIGHT - 2 * MOUNT_HOLE_OFFSET_Y))
rib = s3d.box("Stiffening rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, z=PANEL_THICKNESS, on=s3d.grid(1, 2, 0, 2 * RIB_OFFSET))
s3d.join(panel, ribs)