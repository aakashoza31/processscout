import sand3d as s3d
COVER_WIDTH = 80
COVER_HEIGHT = 60
COVER_THICKNESS = 5
VENT_WIDTH = 8
VENT_HEIGHT = 12
VENT_SPACING_X = 12
VENT_SPACING_Y = 16
NUM_VENT_X = 5
NUM_VENT_Y = 3
EDGE_FILLET_RADIUS = 2
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 10
RIB_SPACING = 10
RIB_THICKNESS = 2

cover = s3d.box("Cover", COVER_WIDTH, COVER_HEIGHT, COVER_THICKNESS)
vertical = s3d.at(s3d.extrude("VerticalOpening", s3d.rect(RIB_THICKNESS, COVER_HEIGHT - 2 * RIB_SPACING), COVER_THICKNESS + 2 * EDGE_FILLET_RADIUS), z=-EDGE_FILLET_RADIUS)
horizontal = s3d.at(s3d.extrude("HorizontalOpening", s3d.rect(COVER_WIDTH - 2 * RIB_SPACING, RIB_THICKNESS), COVER_THICKNESS + 2 * EDGE_FILLET_RADIUS), z=-EDGE_FILLET_RADIUS)
cover = s3d.cut(cover, vertical, horizontal)
s3d.fillet(cover, EDGE_FILLET_RADIUS, edges="top")
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, COVER_WIDTH - 2 * MOUNT_HOLE_OFFSET, COVER_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
vent_tool = s3d.extrude("VentCutter", s3d.rect(VENT_WIDTH, VENT_HEIGHT), COVER_THICKNESS + 2 * EDGE_FILLET_RADIUS)
vent_frames = s3d.grid(NUM_VENT_X, NUM_VENT_Y, VENT_SPACING_X, VENT_SPACING_Y).move(x=-10, y=-6)
vent_tools = s3d.at(vent_tool, on=vent_frames, z=-EDGE_FILLET_RADIUS)
s3d.cut(cover, vent_tools)
