import sand3d as s3d

OCTAGON_DIAMETER = 25.0
LEVER_LENGTH = 80.0

polygon = s3d.polygon(8, OCTAGON_DIAMETER / 2)
lever = s3d.extrude("Octagonal Lever", polygon, LEVER_LENGTH)
