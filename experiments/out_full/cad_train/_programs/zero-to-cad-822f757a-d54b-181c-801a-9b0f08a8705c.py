import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 40
PLATE_THICKNESS = 6
CORNER_RADIUS = 5
CENTRAL_CUT_DIA = 24
FILLET_RADIUS = 1.5
EDGE_CHAMFER = 0.8
MOUNT_HOLE_DIA = 3
MOUNT_HOLE_OFFSET = 12
RIB_WIDTH = 6
RIB_HEIGHT = 3
RIB_OFFSET_Y = CENTRAL_CUT_DIA / 2 + RIB_WIDTH / 2 + 2
BLIND_HOLE_DIA = 4
BLIND_HOLE_DEPTH = 4

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
s3d.hole(plate, CENTRAL_CUT_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
rib_length = PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET
rib = s3d.box("underside_rib", rib_length, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, y=RIB_OFFSET_Y, z=-RIB_HEIGHT)
other_rib = s3d.at(s3d.copy(rib), y=-RIB_OFFSET_Y)
s3d.join(plate, rib, other_rib)