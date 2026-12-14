import sand3d as s3d

COVER_WIDTH = 80
COVER_HEIGHT = 60
COVER_THICKNESS = 8
WALL_THICKNESS = 1.5
PCB_WIDTH = 50
PCB_HEIGHT = 30
PCB_DEPTH = 3
PCB_CLEARANCE = 0.5
TAB_WIDTH = 2
TAB_LENGTH = 20
TAB_THICKNESS = 6
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.5

cover = s3d.box("Cover", COVER_WIDTH, COVER_HEIGHT, COVER_THICKNESS)
inside = s3d.at(s3d.box("Interior cutter", COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS, COVER_THICKNESS - WALL_THICKNESS), z=0)
s3d.cut(cover, inside)
tabs = s3d.at(s3d.box("Side tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), on=s3d.grid(2, 1, COVER_WIDTH + TAB_WIDTH), z=0.25)
s3d.join(cover, tabs)
s3d.chamfer(cover, CHAMFER_DISTANCE, edges="top")
s3d.fillet(cover, FILLET_RADIUS, edges="side")