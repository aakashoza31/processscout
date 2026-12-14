import sand3d as s3d

WIDTH = 500
DEPTH = 400
HEIGHT = 600
TOP_BOTTOM = 400
TOP_THICKNESS = HEIGHT - TOP_BOTTOM
LEG_WIDTH = 40
RAIL_HEIGHT = 40
FRAME_INNER_WIDTH = WIDTH - 2 * LEG_WIDTH
FRAME_INNER_DEPTH = DEPTH - 2 * LEG_WIDTH
APRON_HEIGHT = 150
APRON_BOTTOM = TOP_BOTTOM - APRON_HEIGHT
TRAY_MARGIN = 40
TRAY_DEPTH = 25
TRAY_X = WIDTH - 2 * TRAY_MARGIN
TRAY_Y = DEPTH - 2 * TRAY_MARGIN
SMALL_X = 60
SMALL_Y = 150

# Shift source's positive XY coordinates to a centred footprint; base remains on Z=0.
top = s3d.at(s3d.box("Top", WIDTH, DEPTH, TOP_THICKNESS), z=TOP_BOTTOM)
legs = s3d.at(s3d.box("Legs", LEG_WIDTH, LEG_WIDTH, TOP_BOTTOM), on=s3d.grid(2, 2, WIDTH - LEG_WIDTH, DEPTH - LEG_WIDTH))
legs = s3d.at(legs, z=0)
rails_y = s3d.at(s3d.box("Lower rails Y", FRAME_INNER_WIDTH, LEG_WIDTH, RAIL_HEIGHT), on=s3d.grid(1, 2, 0, DEPTH - LEG_WIDTH), z=0)
rails_x = s3d.at(s3d.box("Lower rails X", LEG_WIDTH, FRAME_INNER_DEPTH, RAIL_HEIGHT), on=s3d.grid(2, 1, WIDTH - LEG_WIDTH), z=0)
apron = s3d.at(s3d.box("Rear apron", FRAME_INNER_WIDTH, LEG_WIDTH, APRON_HEIGHT), x=0, y=DEPTH / 2 - LEG_WIDTH / 2, z=APRON_BOTTOM)
solid = s3d.merge(top, legs, rails_y, rails_x, apron)
tray_tool = s3d.at(s3d.box("Tray cutter", TRAY_X, TRAY_Y, TRAY_DEPTH), z=HEIGHT - TRAY_DEPTH)
s3d.cut(solid, tray_tool)
small_tool = s3d.at(s3d.box("Small recess cutter", SMALL_X, SMALL_Y, TRAY_DEPTH), x=WIDTH * 0.3, y=-DEPTH * 0.25, z=HEIGHT - TRAY_DEPTH)
s3d.cut(solid, small_tool)