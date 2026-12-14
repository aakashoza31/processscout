import sand3d as s3d

PANEL_LENGTH = 80
PANEL_WIDTH = 50
PANEL_THICKNESS = 8
POCKET_LENGTH = 40
POCKET_WIDTH = 30
POCKET_DEPTH = 5
DRAFT_ANGLE = 2
BOSS_RADIUS = 8
BOSS_HEIGHT = 6
BOSS_HOLE_DIA = 4
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 10
EDGE_FILLET_RADIUS = 1.5

panel = s3d.box("panel", PANEL_LENGTH, PANEL_WIDTH, PANEL_THICKNESS)
s3d.fillet(panel, EDGE_FILLET_RADIUS, edges="all")
cutter_clearance = PANEL_THICKNESS
cutter_bottom_z = PANEL_THICKNESS - POCKET_DEPTH - cutter_clearance
cutter_height = POCKET_DEPTH + 2 * cutter_clearance
pocket = s3d.extrude("pocket", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), cutter_height)
pocket = s3d.at(pocket, z=cutter_bottom_z)
pocket_circle = s3d.at(s3d.cylinder("pocket circle", POCKET_WIDTH / 2, cutter_height), x=POCKET_LENGTH / 4, z=cutter_bottom_z)
s3d.join(pocket, pocket_circle)
s3d.cut(panel, pocket)
boss_x = PANEL_LENGTH / 4
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=boss_x, z=PANEL_THICKNESS)
s3d.join(panel, boss)
s3d.hole(panel, BOSS_HOLE_DIA, on=(boss_x, 0))
s3d.hole(panel, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PANEL_LENGTH - 2 * MOUNT_HOLE_OFFSET, PANEL_WIDTH - 2 * MOUNT_HOLE_OFFSET))