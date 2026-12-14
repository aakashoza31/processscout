import sand3d as s3d
OUTER_WIDTH = 20.0
OUTER_HEIGHT = 30.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 1.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 3.2
HOLE_SPACING = 10.0
HOLE_START_OFFSET = 15.0
CHAMFER_DISTANCE = 0.5
HOLE_COUNT = 7

outer = s3d.extrude("Tube", s3d.poly([
    (0, -15), (0, 5), (-25, 5), (-25, 15), (-30, 15), (-30, 5), (-30, -15)
]), TUBE_LENGTH)
inner = s3d.extrude("Cavity", s3d.poly([
    (-1, -14), (-1, 4), (-24, 4), (-24, 14), (-29, 14), (-29, 4), (-29, -14)
]), TUBE_LENGTH)
outer = s3d.at(outer, ry=90, x=-TUBE_LENGTH / 2)
inner = s3d.at(inner, ry=90, x=-TUBE_LENGTH / 2 + WALL_THICKNESS)
s3d.cut(outer, inner)
# Hole frames face down along -Z, like cuts entering through the top.
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=s3d.Frame((5, 0, 30), normal=(0, 0, -1))).move(x=0))
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)