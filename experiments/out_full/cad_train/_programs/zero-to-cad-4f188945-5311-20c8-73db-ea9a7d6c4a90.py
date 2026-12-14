import sand3d as s3d
import math

OUTER_RADIUS = 45.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_RADIUS = 8.0
CENTRAL_HOLE_DEPTH = 5.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET = 2.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 6.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 4.0
TAB_HOLE_RADIUS = 2.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=20.0)

def tab(angle):
    part = s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
    part = s3d.at(part, x=OUTER_RADIUS - TAB_THICKNESS / 2, z=0)
    return s3d.transform(part, rz=angle)

s3d.join(base, [tab(0), tab(90), tab(180), tab(270)])