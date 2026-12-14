import sand3d as s3d
import math

PLATE_SIZE = 80.0
PLATE_THICKNESS = 6.0
CORNER_RADIUS = 8.0
HOLE_DIAMETER = 6.3
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
COUPLER_RADIUS = 12.0
COUPLER_LENGTH = 40.0
HELIX_RADIUS = 13.0
HELIX_PITCH = 10.0
HELIX_TURNS = 3
HELIX_PROFILE_RADIUS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=CORNER_RADIUS), PLATE_THICKNESS)
coupler = s3d.at(s3d.cylinder("coupler", 2 * COUPLER_RADIUS, COUPLER_LENGTH), z=PLATE_THICKNESS)
s3d.join(plate, coupler)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_SIZE - 2 * RIB_SPACING, RIB_HEIGHT), x=-(PLATE_SIZE / 2 - RIB_SPACING), z=-RIB_HEIGHT)
rib_image = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, rib_image)
helix = s3d.helix(2 * HELIX_RADIUS, HELIX_PITCH, HELIX_PITCH * HELIX_TURNS)
groove = s3d.sweep("helical groove cutter", s3d.circle(2 * HELIX_PROFILE_RADIUS), helix)
groove = s3d.at(groove, z=PLATE_THICKNESS)
s3d.cut(plate, groove)
holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=HOLE_OFFSET_X, y=HOLE_OFFSET_Y)
s3d.hole(plate, HOLE_DIAMETER, on=holes)