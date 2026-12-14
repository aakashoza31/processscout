import sand3d as s3d
import math

OUTER_HALF = 71.2
INNER_SQUARE_HALF = 70.0
APERTURE_SIDE = 68.5
APERTURE_RADIUS = 75.0
PLATE_THICKNESS = 0.6
RIM_HEIGHT = 5.0
HOLE_OFFSET = 62.25
HOLE_RADIUS = 2.7

plate = s3d.extrude("Frame", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), PLATE_THICKNESS)
s3d.at(plate, z=-PLATE_THICKNESS)
theta = math.degrees(math.acos(APERTURE_SIDE / APERTURE_RADIUS))
opening = s3d.poly([
    s3d.arc(center=(0, 0), r=APERTURE_RADIUS, start=theta, end=90-theta),
    (APERTURE_RADIUS * math.cos(math.radians(90-theta)), APERTURE_SIDE),
    s3d.arc(center=(0, 0), r=APERTURE_RADIUS, start=90+theta, end=180-theta),
    (-APERTURE_SIDE, APERTURE_RADIUS * math.cos(math.radians(90-theta))),
    s3d.arc(center=(0, 0), r=APERTURE_RADIUS, start=180+theta, end=270-theta),
    (-APERTURE_RADIUS * math.cos(math.radians(theta)), -APERTURE_SIDE),
    s3d.arc(center=(0, 0), r=APERTURE_RADIUS, start=270+theta, end=360-theta),
    (APERTURE_SIDE, -APERTURE_RADIUS * math.cos(math.radians(theta))),
])
s3d.cut(plate, s3d.extrude("Aperture", opening, 2, both=True))
rim = s3d.extrude("Rim", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), RIM_HEIGHT)
inner = s3d.extrude("Inner square", s3d.rect(2 * INNER_SQUARE_HALF, 2 * INNER_SQUARE_HALF), RIM_HEIGHT + 2)
s3d.at(inner, z=-1)
s3d.cut(rim, inner)
s3d.join(plate, rim)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))