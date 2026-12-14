import sand3d as s3d

LENGTH = 150.0
HEIGHT = 70.0
DEPTH = 10.0
WALL = 1.0
TOP_FILLET = 5.0
HOLE_RADIUS = 2.5
HOLE_X = 5.0
HOLE_Y = 29.75

outer_profile = s3d.poly([(-HEIGHT / 2, -DEPTH / 2), (HEIGHT / 2 - TOP_FILLET, -DEPTH / 2), s3d.arc(center=(HEIGHT / 2 - TOP_FILLET, TOP_FILLET), r=TOP_FILLET, start=-90, end=0), (-HEIGHT / 2, DEPTH / 2)])
outer = s3d.extrude("OuterShell", outer_profile, LENGTH, on=s3d.Frame((-LENGTH / 2, 0, DEPTH / 2), normal=(1, 0, 0)))
inner_profile = s3d.poly([(-HEIGHT / 2 - WALL, -DEPTH / 2 + WALL), (HEIGHT / 2 - WALL - TOP_FILLET, -DEPTH / 2 + WALL), s3d.arc(center=(HEIGHT / 2 - WALL - TOP_FILLET, WALL + TOP_FILLET), r=TOP_FILLET, start=-90, end=0), (-HEIGHT / 2 - WALL, DEPTH / 2 - WALL)])
cavity = s3d.extrude("Cavity", inner_profile, LENGTH - 2 * WALL, on=s3d.Frame((-LENGTH / 2 + WALL, 0, DEPTH / 2), normal=(1, 0, 0)))
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_X, HOLE_Y, DEPTH / 2), normal=(0, 0, 1)), depth=DEPTH + 2 * WALL)