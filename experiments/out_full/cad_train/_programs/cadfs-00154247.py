import sand3d as s3d

WIDTH = 52.57
DEPTH = 44.92
EXTRUSION_DEPTH = 25
TOTAL_HEIGHT = 2 * EXTRUSION_DEPTH
WALL_THICKNESS = 2.5
RIM_CHAMFER = 1
CORNER_RADIUS = 5

outer = s3d.box("Hollow box", WIDTH, DEPTH, TOTAL_HEIGHT)
inner = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, TOTAL_HEIGHT + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.fillet(outer, CORNER_RADIUS, edges="side")
s3d.chamfer(outer, RIM_CHAMFER, edges="top", angle=30)