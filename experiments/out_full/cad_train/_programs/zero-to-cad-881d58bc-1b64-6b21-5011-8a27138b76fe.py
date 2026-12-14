import sand3d as s3d
import math

OVERALL_LENGTH = 60.0
OVERALL_WIDTH = 30.0
THICKNESS = 8.0
FLANGE_LENGTH = 20.0
FILLET_RADIUS = 3.0
HEX_FLAT_DIAMETER = 12.0
HEX_HEIGHT = 6.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_OFFSET = 15.0
BOSS_OFFSET = 10.0
CHAMFER_DIST = 1.0

hole_x = -OVERALL_LENGTH / 2 + CLEARANCE_HOLE_OFFSET
hole_area = math.pi * (CLEARANCE_HOLE_DIAMETER / 2) ** 2
face_centroid_x = -hole_area * hole_x / (OVERALL_LENGTH * OVERALL_WIDTH - hole_area)
boss_x = face_centroid_x + FLANGE_LENGTH / 2 - BOSS_OFFSET

plate_profile = s3d.poly([
    (-OVERALL_LENGTH / 2 + CHAMFER_DIST, -OVERALL_WIDTH / 2),
    (OVERALL_LENGTH / 2 - FILLET_RADIUS, -OVERALL_WIDTH / 2),
    s3d.arc(center=(OVERALL_LENGTH / 2 - FILLET_RADIUS, -OVERALL_WIDTH / 2 + FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (OVERALL_LENGTH / 2, OVERALL_WIDTH / 2 - CHAMFER_DIST),
    (OVERALL_LENGTH / 2 - CHAMFER_DIST, OVERALL_WIDTH / 2),
    (-OVERALL_LENGTH / 2 + FILLET_RADIUS, OVERALL_WIDTH / 2),
    s3d.arc(center=(-OVERALL_LENGTH / 2 + FILLET_RADIUS, OVERALL_WIDTH / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (-OVERALL_LENGTH / 2, -OVERALL_WIDTH / 2 + CHAMFER_DIST),
])
plate = s3d.extrude("bracket_plate", plate_profile, THICKNESS)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=(hole_x, 0))
boss = s3d.extrude("hex_boss", s3d.polygon(6, HEX_FLAT_DIAMETER), HEX_HEIGHT)
boss = s3d.at(boss, x=boss_x, z=THICKNESS)
s3d.join(plate, boss)