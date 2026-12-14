import sand3d as s3d

WIDTH = 1372
DEPTH = 609.6
HEIGHT = 1245
THICKNESS = 25
TOP_HEIGHT = 610
BACK_WIDTH = 720
BACK_THICKNESS = 18

# tabletop spans the full width and depth
top = s3d.at(s3d.box("top", WIDTH, DEPTH, THICKNESS), z=TOP_HEIGHT)

# paired side supports extend from the floor to the tabletop
left = s3d.at(s3d.box("left_support", THICKNESS, DEPTH, TOP_HEIGHT), x=-WIDTH / 2 + THICKNESS / 2)
right = s3d.at(s3d.box("right_support", THICKNESS, DEPTH, TOP_HEIGHT), x=WIDTH / 2 - THICKNESS / 2)

# centered rear panel rises from the tabletop to the overall height
back_height = HEIGHT - TOP_HEIGHT - THICKNESS
back = s3d.at(s3d.box("backboard", BACK_WIDTH, BACK_THICKNESS, back_height), y=DEPTH / 2 - BACK_THICKNESS / 2, z=TOP_HEIGHT + THICKNESS)

desk = s3d.join(top, left, right, back)