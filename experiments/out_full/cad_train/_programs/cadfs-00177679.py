import sand3d as s3d
PLATE_RADIUS = 17.125
PLATE_THICKNESS = 2.9
BOLT_CIRCLE_RADIUS = 12.975
DIAGONAL_HOLE_OFFSET = 7.19
HOLE_RADIUS = 1.925
BOSS_RADIUS = 3.9
BOSS_HEIGHT = 3.75
BOSS_HEX_RADIUS = 2.775
SMALL_HEX_RADIUS = 1.9
COUNTERBORE_RADIUS = 3.525
COUNTERBORE_DEPTH = 1.2
BOTTOM_RECESS_RADIUS = 3.4
BOTTOM_RECESS_DEPTH = 2.6
plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(4, BOLT_CIRCLE_RADIUS))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * DIAGONAL_HOLE_OFFSET, 2 * DIAGONAL_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
boss_tool = s3d.at(s3d.extrude("Boss hex socket", s3d.polygon(6, 2 * BOSS_HEX_RADIUS), BOSS_HEIGHT + 0.1), z=PLATE_THICKNESS, rz=90)
s3d.cut(plate, boss_tool)
small_tool = s3d.at(s3d.extrude("Small hex bore", s3d.polygon(6, 2 * SMALL_HEX_RADIUS), 25), rz=90)
s3d.cut(plate, small_tool)
bottom = plate.face("bottom")
s3d.hole(plate, 2 * COUNTERBORE_RADIUS, depth=COUNTERBORE_DEPTH, on=s3d.grid(2, 2, 2 * DIAGONAL_HOLE_OFFSET, 2 * DIAGONAL_HOLE_OFFSET, on=bottom))
s3d.hole(plate, 2 * BOTTOM_RECESS_RADIUS, depth=BOTTOM_RECESS_DEPTH, on=bottom)