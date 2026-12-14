import sand3d as s3d
LEG_HEIGHT = 60.0
LEG_WIDTH = 10.0
HORIZONTAL_SPAN = 30.0
THICKNESS = 10.0
HOLE_DIAMETER = 12.0
FILLET_RADIUS = 2.0
profile = s3d.poly([(-29.73, 0), (-29.73, 60), s3d.arc(center=(-14.73, 77), r=22.67, start=-131.4, end=-408.6), (10.27, 0), s3d.arc(center=(-9.73, -21), r=29, start=43.0, end=-223.0)])
part = s3d.extrude("Part", profile, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=(-14.73, 30) )