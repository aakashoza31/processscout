import sand3d as s3d
import math

OUTER_REFERENCE_RADIUS = 89.62
HALF_CHORD = 19.05
POLYGON_COUNT = 15
WALL_THICKNESS = 14.82
EXTRUSION_DEPTH = 177.8
EXTRUSION_OFFSET = 25.4

outer_radius = math.sqrt(OUTER_REFERENCE_RADIUS ** 2 + HALF_CHORD ** 2)
inner_radius = outer_radius - WALL_THICKNESS / math.cos(math.pi / POLYGON_COUNT)

shell = s3d.extrude("ParametricShell", s3d.polygon(POLYGON_COUNT, 2 * outer_radius), EXTRUSION_DEPTH)
shell = s3d.at(shell, rz=-78)
cavity = s3d.extrude("cavity", s3d.polygon(POLYGON_COUNT, 2 * inner_radius), EXTRUSION_DEPTH - WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS, rz=-78)
s3d.cut(shell, cavity)