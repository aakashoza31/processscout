import sand3d as s3d
import math

NUM_TEETH = 22
OUTER_RADIUS = 30.0
GEAR_THICKNESS = 10.0
TAPER_ANGLE = 15.0
BORE_DIAMETER = 12.0
CHAMFER_DISTANCE = 0.5
TOOTH_HEIGHT = 4.0
RIB_COUNT = 12
RIB_WIDTH = 3.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.5

body = s3d.extrude("gear body", s3d.circle(2 * OUTER_RADIUS), GEAR_THICKNESS, taper=TAPER_ANGLE)
tooth_width = (2 * math.pi * OUTER_RADIUS / NUM_TEETH) * 0.8
tooth = s3d.box("tooth", tooth_width, TOOTH_HEIGHT, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, OUTER_RADIUS + TOOTH_HEIGHT / 2))
s3d.join(body, teeth)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), z=GEAR_THICKNESS - RIB_DEPTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - 5))
s3d.join(body, ribs)
s3d.hole(body, BORE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side", angle=1.0)