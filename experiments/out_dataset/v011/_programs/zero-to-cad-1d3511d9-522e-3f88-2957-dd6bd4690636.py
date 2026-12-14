import sand3d as s3d

OUTER_LEG_LENGTH = 80.0
OUTER_LEG_WIDTH = 30.0
EXTRUDE_DEPTH = 30.0
WALL_THICKNESS = 3.0
OUTER_CHAMFER = 1.0
HOLE_DIAMETER = 10.0
HOLE_OFFSET = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 4.0

outer = s3d.poly([(-40, -40), (40, -40), (40, -10), (-10, -10), (-10, 40), (-40, 40)])
base = s3d.extrude("L_shell", outer, EXTRUDE_DEPTH)
inner = s3d.poly([(-37, -37), (37, -37), (37, -13), (-13, -13), (-13, 37), (-37, 37)])
cavity = s3d.at(s3d.extrude("Cavity", inner, EXTRUDE_DEPTH), z=-WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, HOLE_DIAMETER, on=(-40 + WALL_THICKNESS + HOLE_OFFSET, -40 + WALL_THICKNESS + HOLE_OFFSET), depth=EXTRUDE_DEPTH + 2 * WALL_THICKNESS)
s3d.chamfer(base, OUTER_CHAMFER)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=15, y=-8, z=10)
