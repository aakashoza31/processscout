import sand3d as s3d
import math

TOTAL_LENGTH = 80.0
INLET_WIDTH = 50.0
INLET_HEIGHT = 30.0
OUTLET_WIDTH = 30.0
OUTLET_HEIGHT = 20.0
SEGMENT_HEIGHT = 10.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
VENT_DIAMETER = 6.0
VENT_OFFSET = 20.0
CHAMFER_SIZE = 1.0

mid_height = INLET_HEIGHT + (OUTLET_HEIGHT - INLET_HEIGHT) / 2
rib_start_y = mid_height / 2
body_y = -(rib_start_y + TOTAL_LENGTH / 2) / 2
body = s3d.loft("Manifold", s3d.at(s3d.rect(INLET_WIDTH, INLET_HEIGHT), y=body_y, z=0), s3d.at(s3d.rect(OUTLET_WIDTH, OUTLET_HEIGHT), y=body_y, z=TOTAL_LENGTH))
rib_y = rib_start_y + TOTAL_LENGTH / 2 + body_y
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, TOTAL_LENGTH, RIB_HEIGHT), y=rib_y, z=TOTAL_LENGTH / 2)
body = s3d.join(body, rib)
body = s3d.hole(body, VENT_DIAMETER, on=s3d.Frame((0, rib_start_y + VENT_OFFSET + body_y, TOTAL_LENGTH / 2), normal=(1, 0, 0)))
body = s3d.chamfer(body, CHAMFER_SIZE, angle=30)