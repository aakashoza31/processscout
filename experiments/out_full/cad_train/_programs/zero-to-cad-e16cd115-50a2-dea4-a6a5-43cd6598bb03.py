import sand3d as s3d
import math
OUTER_RADIUS = 45
THICKNESS = 10
CENTRAL_HOLE_DIAMETER = 12
HOLE_DIAMETER = 8
HOLE_CIRCLE_RADIUS = 30
CHAMFER_DISTANCE = 0.8
TAB_WIDTH = 12
TAB_LENGTH = 20
TAB_DEPTH = 4
RIB_WIDTH = 5
RIB_DEPTH = 3
RIB_SPACING = 20
base = s3d.cylinder("base", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_CIRCLE_RADIUS))
s3d.chamfer(base, CHAMFER_DISTANCE)
tabs = s3d.box("tab_cutter", TAB_WIDTH, TAB_LENGTH, TAB_DEPTH + CHAMFER_DISTANCE)
tabs = s3d.at(tabs, z=THICKNESS - TAB_DEPTH)
tabs = s3d.at(tabs, on=s3d.ring(4, OUTER_RADIUS, start=0, angle=360))
s3d.cut(base, tabs)
ribs = s3d.box("rib_cutter", RIB_WIDTH, OUTER_RADIUS * 2, RIB_DEPTH + CHAMFER_DISTANCE)
ribs = s3d.at(ribs, z=THICKNESS - RIB_DEPTH)
ribs = s3d.at(ribs, on=s3d.grid(5, 1, RIB_SPACING))
s3d.cut(base, ribs)