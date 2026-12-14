import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_WIDTH = 4.0
VENT_ROWS = 3
VENT_SPACING = 8.0
CHAMFER_DIST = 1.5
CONNECTOR_HOLE_DIA = 5.0

panel = s3d.extrude("Shelled bottom panel", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), WALL_THICKNESS)
vent = s3d.box("vent tool", VENT_SLOT_LENGTH, WALL_THICKNESS * 3, VENT_SLOT_WIDTH)
vent = s3d.at(vent, y=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=-WALL_THICKNESS / 2)
s3d.cut(panel, vent)
s3d.hole(panel, CONNECTOR_HOLE_DIA, depth=WALL_THICKNESS)
s3d.chamfer(panel, CHAMFER_DIST, edges="side", angle=30)
