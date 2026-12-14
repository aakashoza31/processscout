import sand3d as s3d
import math

OUTER_RADIUS = 45
BODY_WIDTH = 15
HUB_RADIUS = 18
HUB_HEIGHT = 8
HUB_WALL_THICKNESS = 2
TOOTH_COUNT = 12
TOOTH_HEIGHT = 5
TOOTH_WIDTH_FACTOR = 0.6
CHAMFER_DISTANCE = 1
FILLET_RADIUS = 2
TAP_HOLE_DIAMETER = 4
TAP_HOLE_DEPTH = HUB_HEIGHT + 2

TOOTH_WIDTH = (2 * math.pi * OUTER_RADIUS) / TOOTH_COUNT * TOOTH_WIDTH_FACTOR
TOOTH_CENTER_RADIUS = OUTER_RADIUS + TOOTH_HEIGHT / 2 - 1.0
Z_SHIFT = BODY_WIDTH / 2
body = s3d.at(s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_WIDTH), z=Z_SHIFT)
hub = s3d.at(s3d.cylinder("Hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=Z_SHIFT + BODY_WIDTH)
s3d.join(body, hub)
cavity = s3d.at(s3d.cylinder("Hub cavity", 2 * (HUB_RADIUS - HUB_WALL_THICKNESS), HUB_HEIGHT - 2 * HUB_WALL_THICKNESS), z=Z_SHIFT + BODY_WIDTH + HUB_WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS, edges="top")
tooth = s3d.box("Tooth", TOOTH_HEIGHT, TOOTH_WIDTH, BODY_WIDTH)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, TOOTH_CENTER_RADIUS))
s3d.join(body, teeth)
s3d.hole(body, TAP_HOLE_DIAMETER, depth=TAP_HOLE_DEPTH, on=s3d.ring(3, HUB_RADIUS / 2).move(z=Z_SHIFT + BODY_WIDTH + HUB_HEIGHT - TAP_HOLE_DEPTH / 2))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")