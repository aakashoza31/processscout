import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
FLANGE_WIDTH = 10.0
FLANGE_HEIGHT = 8.0
VENT_DIAMETER = 12.0
VENT_DEPTH = 4.0
MOUNT_HOLE_DIA = 4.5
MOUNT_HOLE_OFFSET = 6.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0

outer_width = COVER_WIDTH + 2 * FLANGE_WIDTH
outer_height = COVER_HEIGHT + 2 * FLANGE_WIDTH
frame = s3d.box("cover frame", outer_width, outer_height, FLANGE_HEIGHT)
s3d.fillet(frame, FILLET_RADIUS, edges="side")
s3d.pocket(frame, s3d.rect(COVER_WIDTH, COVER_HEIGHT), depth=FLANGE_HEIGHT, on=frame.face("top"))
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="top bottom", angle=45)
rib_x = s3d.box("rib x", RIB_THICKNESS, COVER_HEIGHT - 2 * FLANGE_WIDTH, RIB_HEIGHT)
rib_x = s3d.at(rib_x, x=COVER_WIDTH / 2 - FLANGE_WIDTH - RIB_THICKNESS / 2, z=COVER_THICKNESS / 2 - RIB_HEIGHT / 2)
rib_y = s3d.box("rib y", COVER_WIDTH - 2 * FLANGE_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib_y = s3d.at(rib_y, y=COVER_HEIGHT / 2 - FLANGE_WIDTH - RIB_THICKNESS / 2, z=COVER_THICKNESS / 2 - RIB_HEIGHT / 2)
s3d.join(rib_x, rib_y)
