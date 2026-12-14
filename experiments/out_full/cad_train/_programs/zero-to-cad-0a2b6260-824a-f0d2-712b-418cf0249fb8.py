import sand3d as s3d

FLANGE_SIDE = 80.0
FLANGE_THICKNESS = 10.0
CORNER_FILLET_RADIUS = 4.0
RECESS_RADIUS = 15.0
RECESS_DEPTH = 6.0
THROUGH_HOLE_RADIUS = 5.0
MOUNT_HOLE_RADIUS = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = FLANGE_THICKNESS - 2.0
CHAMFER_DISTANCE = 1.0

rib_actual_height = RIB_HEIGHT + CHAMFER_DISTANCE / 100
flange = s3d.at(s3d.extrude("flange", s3d.rect(FLANGE_SIDE, FLANGE_SIDE, r=CORNER_FILLET_RADIUS), FLANGE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(flange, CHAMFER_DISTANCE, edges="top bottom")
s3d.hole(flange, THROUGH_HOLE_RADIUS * 2)
s3d.pocket(flange, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=flange.face("top"))
s3d.hole(flange, MOUNT_HOLE_RADIUS * 2, on=s3d.grid(2, 2, FLANGE_SIDE - 2 * MOUNT_HOLE_OFFSET, FLANGE_SIDE - 2 * MOUNT_HOLE_OFFSET))
rib_spacing = FLANGE_SIDE - 2 * MOUNT_HOLE_OFFSET - RIB_WIDTH
rib = s3d.box("underside_rib", RIB_WIDTH, RIB_WIDTH, rib_actual_height)
ribs = s3d.at(rib, on=s3d.grid(2, 2, RIB_WIDTH + rib_spacing, RIB_WIDTH + rib_spacing))
s3d.join(flange, ribs)