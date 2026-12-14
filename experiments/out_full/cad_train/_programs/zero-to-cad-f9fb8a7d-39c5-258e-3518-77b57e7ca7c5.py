import sand3d as s3d
import math

OUTER_RADIUS = 30.0
TAB_WIDTH = 12.0
TAB_LENGTH = 18.0
THICKNESS = 15.0
CENTRAL_HOLE_DIA = 10.0
HEX_SLOT_FLAT = 14.0
HEX_SLOT_RADIUS = HEX_SLOT_FLAT / math.sqrt(3.0)
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 22.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
CHAMFER_DIST = 1.0

plate = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING), z=THICKNESS)
s3d.join(plate, ribs)