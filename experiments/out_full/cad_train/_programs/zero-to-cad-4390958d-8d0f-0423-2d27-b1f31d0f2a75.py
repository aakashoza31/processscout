import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
HEX_FLAT_TO_FLAT = 40.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 25.0
RIB_PROFILE_WIDTH = 4.0
RIB_PROFILE_HEIGHT = 2.0
RIB_OFFSET_FROM_EDGE = 3.0
EDGE_CHAMFER = 1.0
HEX_CHAMFER = 0.5

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
hexagon = s3d.extrude("hexagon cutter", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.radians(30))), PLATE_THICKNESS * 3, both=True)
s3d.cut(plate, hexagon)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0), (0, MOUNT_HOLE_OFFSET), (0, -MOUNT_HOLE_OFFSET)])
s3d.chamfer(plate, EDGE_CHAMFER)
rib_radius = OUTER_DIAMETER / 2 - RIB_OFFSET_FROM_EDGE
rib = s3d.tube("circumferential rib", 2 * (rib_radius + RIB_PROFILE_WIDTH / 2), 2 * (rib_radius - RIB_PROFILE_WIDTH / 2), RIB_PROFILE_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS / 2 - RIB_PROFILE_HEIGHT / 2)
s3d.join(plate, rib)