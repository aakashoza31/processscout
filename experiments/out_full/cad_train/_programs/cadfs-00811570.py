import sand3d as s3d

HALF_WIDTH = 25
PLATE_THICKNESS = 5
LEG_WIDTH = 5
LEG_SPACING_OFFSET = 3.2
LEG_INNER_OFFSET = 11.8
LEG_OUTER_OFFSET = 20
LEG_HEIGHT = 50
CROSSBAR_DEPTH = 5

plate = s3d.at(s3d.box("Top plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, PLATE_THICKNESS), z=LEG_HEIGHT)
outer_support = s3d.at(s3d.box("Outer support", LEG_WIDTH, 2 * HALF_WIDTH, LEG_HEIGHT), x=-(LEG_OUTER_OFFSET + LEG_WIDTH / 2))
inner_support = s3d.at(s3d.box("Inner support", LEG_WIDTH, 2 * HALF_WIDTH, LEG_HEIGHT), x=-(LEG_INNER_OFFSET + LEG_WIDTH / 2))
rear_panel = s3d.at(s3d.box("Rear panel", 2 * HALF_WIDTH, PLATE_THICKNESS, LEG_HEIGHT), y=-HALF_WIDTH + PLATE_THICKNESS / 2)
s3d.join(plate, outer_support, inner_support, rear_panel)