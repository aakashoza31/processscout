import sand3d as s3d

WIDTH = 247.3
HEIGHT = 144.8
THICKNESS = 1.0
ARCH_RADIUS = 15.5

# Measured outline vertices in centred-x and bottom-edge profile coordinates, rounded to 0.01 mm.
OUTLINE_POINTS = [(-123.65, 0), (123.65, 0), (123.65, 131.70), (13.83, 131.70), (13.83, 144.80), (-4.18, 144.80), (-4.18, 131.70), (-123.65, 131.70)]
plate = s3d.extrude("plate", s3d.poly(OUTLINE_POINTS), THICKNESS)

# Two measured hole centres in the same profile coordinates.
HOLE_CENTRES = [(-79.1375, 47.5), (-43.1375, 47.5)]
s3d.hole(plate, 6.0, on=HOLE_CENTRES)

arch_tool = s3d.extrude("arch_tool", s3d.circle(2 * ARCH_RADIUS), THICKNESS)
s3d.at(arch_tool, x=-85.825, y=11.375)
s3d.cut(plate, arch_tool)
s3d.at(plate, y=-72.4)