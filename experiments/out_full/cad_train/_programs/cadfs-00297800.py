import sand3d as s3d

LENGTH = 2995
WIDTH = 100
THICKNESS = 20
HOLE_RADIUS = 6.25
HOLE_DIAMETER = HOLE_RADIUS * 2

plate = s3d.box("PerforatedPlate", LENGTH, WIDTH, THICKNESS)
top_regular = s3d.grid(4, 1, 300, on=s3d.Frame((-867.5, 25, 0)))
top_late = s3d.grid(6, 1, 215, on=s3d.Frame((592.5, 25, 0)))
bottom_regular = s3d.grid(5, 1, 300, on=s3d.Frame((-867.5, -30, 0)))
bottom_late = s3d.grid(7, 1, 215, on=s3d.Frame((582.5, -30, 0)))
top_holes = [*top_regular, s3d.Frame((-157.5, 25, 0)), *top_late, s3d.Frame((1357.5, 25, 0))]
bottom_holes = [*bottom_regular, s3d.Frame((-52.5, -30, 0)), *bottom_late, s3d.Frame((1477.5, -30, 0))]
s3d.hole(plate, HOLE_DIAMETER, on=top_holes)
s3d.hole(plate, HOLE_DIAMETER, on=bottom_holes)