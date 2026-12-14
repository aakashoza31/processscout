import sand3d as s3d

PLATE_SIDE = 51
PLATE_THICKNESS = 3
LEG_DEPTH = 25
LEG_THICKNESS = 3
CORNER_OFFSET = 10
CORNER_HOLE_DIAMETER = 3.5
CENTER_HOLE_DIAMETER = 8
BEND_RADIUS = 3

half_side = PLATE_SIDE / 2
body = s3d.at(s3d.box("Bracket", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS), z=LEG_DEPTH - PLATE_THICKNESS / 2)
leg = s3d.box("leg", LEG_DEPTH, LEG_THICKNESS, LEG_DEPTH)
leg = s3d.at(leg, y=-half_side + LEG_THICKNESS / 2)
other_leg = s3d.transform(s3d.copy(leg), mirror="y")
s3d.join(body, leg, other_leg)
s3d.hole(body, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_SIDE - 2 * CORNER_OFFSET, PLATE_SIDE - 2 * CORNER_OFFSET))
s3d.hole(body, CENTER_HOLE_DIAMETER)
