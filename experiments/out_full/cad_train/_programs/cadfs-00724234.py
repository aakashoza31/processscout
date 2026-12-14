import sand3d as s3d

EXTRUSION_DEPTH = 75.184
WALL_THICKNESS = 2.54

OUTER_OUTLINE = [(-31.44, 51.62), (20.49, 58.63), (58.34, 22.40), (53.61, -29.78), (9.87, -58.63), (-39.95, -42.41), (-58.34, 6.66)]
outer = s3d.poly(OUTER_OUTLINE)
inner = s3d.offset(outer, -WALL_THICKNESS)
shell = s3d.extrude("PolygonShell", outer, EXTRUSION_DEPTH)
cavity = s3d.at(s3d.extrude("cavity", inner, EXTRUSION_DEPTH - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, cavity)