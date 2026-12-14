import sand3d as s3d
import math

BODY_OUTER_RADIUS = 30
BODY_LENGTH = 80
WALL_THICKNESS = 4
COOLANT_HOLE_RADIUS = 5
POCKET_DEPTH = 15
POCKET_HEIGHT = 20
POCKET_CENTER_Z = 40
POCKET_CORNER_RADIUS = 2
CHAMFER_SIZE = 1
RIB_WIDTH = 5
RIB_HEIGHT = 20
RIB_THICKNESS = 2
RIB_SPACING_DEG = 30

INNER_RADIUS = BODY_OUTER_RADIUS - WALL_THICKNESS
CAVITY_HEIGHT = BODY_LENGTH - 2 * WALL_THICKNESS
body = s3d.cylinder("Body", 2 * BODY_OUTER_RADIUS, BODY_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * COOLANT_HOLE_RADIUS, on=body.face("top"), depth=WALL_THICKNESS + 2)
pocket_width = POCKET_DEPTH + 2
pocket_thickness = WALL_THICKNESS + 0.1
pocket = s3d.box("side pocket cutter", pocket_width, pocket_thickness, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=INNER_RADIUS - POCKET_DEPTH / 2, y=-pocket_thickness / 2, z=POCKET_CENTER_Z - POCKET_HEIGHT / 2)
s3d.cut(body, pocket)
RIB_RADIAL_DEPTH = RIB_THICKNESS + WALL_THICKNESS / 2
RIB_CENTER_RADIUS = BODY_OUTER_RADIUS + RIB_THICKNESS / 2 - WALL_THICKNESS / 4
rib = s3d.box("rim rib", RIB_RADIAL_DEPTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(int(360 / RIB_SPACING_DEG), RIB_CENTER_RADIUS), z=BODY_LENGTH - RIB_HEIGHT / 2)
s3d.join(body, ribs)