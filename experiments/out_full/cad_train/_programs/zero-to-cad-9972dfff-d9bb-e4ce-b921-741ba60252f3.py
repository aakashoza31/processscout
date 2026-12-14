import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 8.0
TAPER_LENGTH = 12.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
PIVOT_DIAMETER = 5.0
PIVOT_CLEARANCE = 0.2
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_SPACING = 40.0
SIDE_POCKET_DEPTH = 3.0
SIDE_POCKET_MARGIN = 2.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 0.5
RELIEF_CUT_WIDTH = 6.0
RELIEF_CUT_DEPTH = 2.5
RIB_POCKET_MARGIN = 1.0

half_len = LEVER_LENGTH / 2
half_w = LEVER_WIDTH / 2
central_len = LEVER_LENGTH - 2 * TAPER_LENGTH
body = s3d.extrude("LeverBody", s3d.poly([(-half_len, 0), (-half_len + TAPER_LENGTH, half_w), (half_len - TAPER_LENGTH, half_w), (half_len, 0), (half_len - TAPER_LENGTH, -half_w), (-half_len + TAPER_LENGTH, -half_w)], chamfer=CHAMFER_SIZE), LEVER_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, central_len, r=FILLET_RADIUS), RIB_HEIGHT), z=LEVER_THICKNESS)
s3d.join(body, rib)
rib_pocket_width = RIB_WIDTH - 2 * RIB_POCKET_MARGIN
rib_pocket_length = central_len - 2 * RIB_POCKET_MARGIN
s3d.pocket(body, s3d.rect(rib_pocket_width, rib_pocket_length), depth=RIB_HEIGHT - 0.5, on=body.face("top"))
s3d.hole(body, PIVOT_DIAMETER + PIVOT_CLEARANCE)
s3d.cut(body, s3d.at(s3d.box("relief", RELIEF_CUT_WIDTH, RELIEF_CUT_DEPTH, LEVER_THICKNESS + RIB_HEIGHT + 0.4), on=s3d.grid(2, 1, 2 * (PIVOT_DIAMETER / 2 + RELIEF_CUT_WIDTH / 2))))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_SPACING))
s3d.pocket(body, s3d.rect(LEVER_WIDTH - SIDE_POCKET_MARGIN, central_len - SIDE_POCKET_MARGIN), depth=SIDE_POCKET_DEPTH, on=body.face("bottom"))