import sand3d as s3d
import math

FLANGE_SIZE = 80.0
FLANGE_THICKNESS = 10.0
CUTOUT_WIDTH = 40.0
CUTOUT_HEIGHT = 30.0
CHAMFER_DIST = 2.0
OUTER_FILLET_RADIUS = 3.0
INNER_FILLET_RADIUS = 1.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0

plate = s3d.extrude("Flange", s3d.rect(FLANGE_SIZE, FLANGE_SIZE, r=OUTER_FILLET_RADIUS), FLANGE_THICKNESS)
opening = s3d.extrude("Opening tool", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT, r=INNER_FILLET_RADIUS), FLANGE_THICKNESS + 2.0)
opening = s3d.at(opening, z=-1.0)
s3d.cut(plate, opening)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, math.sqrt(2.0) * MOUNT_HOLE_OFFSET, start=45.0))

rib_count = int((FLANGE_SIZE - 2.0 * MOUNT_HOLE_OFFSET) // RIB_SPACING) + 1
rib_offset = -(FLANGE_SIZE / 2.0 - MOUNT_HOLE_OFFSET) + (rib_count - 1) * RIB_SPACING / 2.0
rib_rows = s3d.at(s3d.extrude("Horizontal rib", s3d.rect(FLANGE_SIZE - 2.0 * MOUNT_HOLE_OFFSET, RIB_THICKNESS), RIB_HEIGHT), z=FLANGE_THICKNESS)
rib_rows = s3d.at(rib_rows, on=s3d.grid(1, rib_count, 0, RIB_SPACING).move(y=rib_offset))
rib_columns = s3d.at(s3d.extrude("Vertical rib", s3d.rect(RIB_THICKNESS, FLANGE_SIZE - 2.0 * MOUNT_HOLE_OFFSET), RIB_HEIGHT), z=FLANGE_THICKNESS)
rib_columns = s3d.at(rib_columns, on=s3d.grid(rib_count, 1, RIB_SPACING, 0).move(x=rib_offset))
s3d.join(plate, rib_rows, rib_columns)