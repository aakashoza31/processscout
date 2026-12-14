import sand3d as s3d
SIDE = 76.2
THICKNESS = 19.05
SIDE_EDGE_RADIUS = 4.445
HOLE_DIAMETER = 9.525
HOLE_SPACING = 25.4

plate = s3d.box("RoundedPlate", SIDE, SIDE, THICKNESS)
s3d.fillet(plate, SIDE_EDGE_RADIUS, edges=["top", "bottom"])
side_holes = [s3d.Frame((0, -HOLE_SPACING, THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, HOLE_SPACING, THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(plate, HOLE_DIAMETER, depth=SIDE + HOLE_DIAMETER, on=side_holes)