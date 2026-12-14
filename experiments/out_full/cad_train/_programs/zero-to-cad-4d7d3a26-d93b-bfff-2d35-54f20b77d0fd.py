import sand3d as s3d
import math

OUTER_RADIUS = 35.0
INNER_RADIUS = 20.0
HEIGHT = 60.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
INLET_WIDTH = 15.0
INLET_DEPTH = 8.0
OUTLET_RADIUS = 10.0
OUTLET_CHAMFER = 1.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 25.0
INLET_EXTRA_DEPTH = 0.2
HOLE_EXTRA_DEPTH = 0.1
CUTTER_EXTENSION = 1.0

body = s3d.cylinder("Housing", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.cylinder("Cavity", 2 * INNER_RADIUS, HEIGHT - OUTLET_RADIUS)
s3d.cut(body, cavity)
outlet_depth = 2 * OUTLET_RADIUS + 5 + CUTTER_EXTENSION
outlet = s3d.at(s3d.cylinder("Outlet cutter", 2 * OUTLET_RADIUS, outlet_depth), z=HEIGHT-outlet_depth/2)
s3d.cut(body, outlet)
inlet_cut_depth = WALL_THICKNESS + INLET_EXTRA_DEPTH
inlet = s3d.at(s3d.box("Inlet cutter", inlet_cut_depth, INLET_DEPTH, INLET_WIDTH), x=-inlet_cut_depth/2, y=INNER_RADIUS+WALL_THICKNESS/2, z=HEIGHT/3)
s3d.cut(body, inlet)
hole_cut_depth = WALL_THICKNESS + HOLE_EXTRA_DEPTH + CUTTER_EXTENSION
hole_tool = s3d.cylinder("Mount hole cutter", MOUNT_HOLE_DIA, hole_cut_depth)
hole_a = s3d.at(hole_tool, x=-hole_cut_depth/2, y=INNER_RADIUS+WALL_THICKNESS/2, z=HEIGHT/2-MOUNT_HOLE_SPACING/2, ry=90)
hole_b = s3d.at(s3d.copy(hole_tool), x=-hole_cut_depth/2, y=INNER_RADIUS+WALL_THICKNESS/2, z=HEIGHT/2+MOUNT_HOLE_SPACING/2, ry=90)
s3d.cut(body, hole_a, hole_b)
s3d.split(body, s3d.Frame((0, 0, 0), normal=(1, 0, 0)), keep="above")
s3d.transform(body, ry=90, x=-HEIGHT/2, z=OUTER_RADIUS)
