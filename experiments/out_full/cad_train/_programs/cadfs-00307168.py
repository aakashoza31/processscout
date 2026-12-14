import sand3d as s3d
import math

BASE_THICKNESS = 15.0
RIB_HEIGHT = 20.0
RIB_START_X = 0.0
RIB_END_X = 135.0
RIB_BOTTOM_Y = 36.0
RIB_TOP_Y = 40.0
LEFT_FILLET_RADIUS = 8.0
OUTER_ARC_RADIUS = 25.0
OUTER_ARC_CENTER_X = 150.0
OUTER_ARC_CENTER_Y = 15.0
SMALL_HOLE_RADIUS = 2.25
LARGE_HOLE_RADIUS = 4.5
CENTER_HOLE_RADIUS = 6.0

# Source footprint is centred from x=0..175 and y=-10..40.
plate = s3d.extrude("base", s3d.poly([
    s3d.arc(center=(8, 8), r=LEFT_FILLET_RADIUS, start=180, end=270),
    (130, 0),
    s3d.arc(center=(OUTER_ARC_CENTER_X, OUTER_ARC_CENTER_Y), r=OUTER_ARC_RADIUS, start=216.87, end=450),
    (0, 40), (0, 8)
]), BASE_THICKNESS)
plate = s3d.at(plate, x=-87.5, y=-15)
# Through-hole rows: source pattern coordinates shifted by (-87.5,-15).
small_holes = [(-77.5,-7),(-77.5,10),(-47.5,10),(-47.5,-7),(-17.5,10),(-17.5,-7),(12.5,10),(12.5,-7)]
s3d.hole(plate, 2*SMALL_HOLE_RADIUS, on=small_holes)
# Irregular five-hole arc pattern: original measured source locations, shifted and rounded to 0.01 mm.
end_holes = [(62.5,17),(75.52,10.93),(79.24,-2.95),(71.0,-14.72),(56.69,-15.97)]
s3d.hole(plate, 2*LARGE_HOLE_RADIUS, on=end_holes)
s3d.hole(plate, 2*CENTER_HOLE_RADIUS, on=(62.5,0))
rib = s3d.extrude("raised_rib", s3d.rect(RIB_END_X-RIB_START_X, RIB_TOP_Y-RIB_BOTTOM_Y), RIB_HEIGHT)
rib = s3d.at(rib, x=-20, y=23, z=BASE_THICKNESS)
rib = s3d.chamfer(rib, 4.0, edges="side", angle=45)