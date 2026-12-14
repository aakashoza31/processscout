import sand3d as s3d

PART_LENGTH = 50.0
PART_WIDTH = 15.0
PART_DEPTH = 10.0
PART_X0 = -23.16
PART_Y0 = -7.33
ENGRAVING_DEPTH = 7.0
GEAR_OUTER_RADIUS = 3.15
GEAR_INNER_RADIUS = 2.75
GEAR_TEETH = 24
SMALL_HOLE_RADIUS = 0.75

part = s3d.box("Part", PART_LENGTH, PART_WIDTH, PART_DEPTH)
s3d.hole(part, SMALL_HOLE_RADIUS * 2, on=(7.56, 3.73))
mark = s3d.extrude("CentralMark", s3d.polygon(GEAR_TEETH * 2, GEAR_OUTER_RADIUS * 2), ENGRAVING_DEPTH)
s3d.at(mark, x=-1.84, y=-0.165, z=PART_DEPTH - ENGRAVING_DEPTH)
s3d.cut(part, mark)
lettering = s3d.extrude("Engraving", s3d.text("3F     .30", 5.0), ENGRAVING_DEPTH)
s3d.at(lettering, z=PART_DEPTH - ENGRAVING_DEPTH)
s3d.cut(part, lettering)