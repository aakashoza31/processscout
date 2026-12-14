import sand3d as s3d
import math

BLOCK_WIDTH = 80.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 20.0
POCKET_CHORD = 50.0
POCKET_SAGITTA = 10.0
POCKET_THICKNESS = 8.0
POCKET_HEIGHT = 10.0
POCKET_OFFSET_Y = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 12.0
HOLE_COUNT = 4
HOLE_SPACING = 12.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 0.5

arc_radius = POCKET_CHORD ** 2 / (8.0 * POCKET_SAGITTA) + POCKET_SAGITTA / 2.0
arc_angle = math.degrees(2.0 * math.asin(POCKET_CHORD / (2.0 * arc_radius)))
arc_center_y = arc_radius - POCKET_SAGITTA
pocket_center_y = POCKET_OFFSET_Y + POCKET_THICKNESS / 2.0
pocket_center_z = (BLOCK_HEIGHT - POCKET_HEIGHT) / 2.0
body = s3d.box("Parametric block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
path = s3d.arc(center=(0, arc_center_y + pocket_center_y), r=arc_radius, start=180, end=180 + arc_angle)
cutter = s3d.sweep("Swept pocket cutter", s3d.rect(POCKET_THICKNESS, POCKET_HEIGHT), path)
cutter = s3d.at(cutter, z=pocket_center_z)
body = s3d.cut(body, cutter)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=BLOCK_HEIGHT))
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
s3d.fillet(body, FILLET_RADIUS, edges="side")