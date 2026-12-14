import sand3d as s3d
import math

BODY_DIAMETER = 80
BODY_HEIGHT = 60
WALL_THICKNESS = 5
CYL_EXT_DIAMETER = 30
CYL_EXT_HEIGHT = 20
CENTRAL_BORE_DIAMETER = 20
FLANGE_OUTER_DIAMETER = 100
FLANGE_THICKNESS = 8
FLANGE_HOLE_DIAMETER = 10
FLANGE_HOLE_MARGIN = 8
TAPPED_HOLE_DIAMETER = 6
TAPPED_HOLE_DEPTH = 12
PORT_WIDTH = 20
PORT_HEIGHT = 10
PORT_DEPTH = 40
RIB_WIDTH = 8
RIB_HEIGHT = 15
RIB_THICKNESS = 3
RIB_COUNT = 4
CHAMFER_SIZE = 2

flange = s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_THICKNESS)
body = s3d.cylinder("body", BODY_DIAMETER, BODY_HEIGHT)
s3d.join(flange, body)
neck_height = CYL_EXT_HEIGHT - CHAMFER_SIZE
neck = s3d.at(s3d.cylinder("neck", CYL_EXT_DIAMETER, neck_height), z=BODY_HEIGHT)
neck_chamfer = s3d.at(s3d.cone("neck chamfer", CYL_EXT_DIAMETER, CHAMFER_SIZE, d2=CYL_EXT_DIAMETER - 2 * CHAMFER_SIZE), z=BODY_HEIGHT + neck_height)
s3d.join(flange, neck, neck_chamfer)
s3d.hole(flange, CENTRAL_BORE_DIAMETER, depth=BODY_HEIGHT + CYL_EXT_HEIGHT, csk=(CENTRAL_BORE_DIAMETER + 2 * CHAMFER_SIZE, 90), on=(0, 0))
s3d.hole(flange, FLANGE_HOLE_DIAMETER, on=(FLANGE_OUTER_DIAMETER / 2 - FLANGE_HOLE_MARGIN, 0))
rib_radius = math.hypot(BODY_DIAMETER / 2 - WALL_THICKNESS, BODY_HEIGHT / 2)
rib_start = math.degrees(math.atan2(BODY_HEIGHT / 2, BODY_DIAMETER / 2 - WALL_THICKNESS))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius, start=rib_start))
s3d.join(flange, ribs)