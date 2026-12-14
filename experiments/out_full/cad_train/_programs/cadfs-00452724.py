import sand3d as s3d
TRAY_WIDTH = 600.0
TRAY_DEPTH = 600.0
TRAY_HEIGHT = 25.4
WALL_THICKNESS = 2.54
LEG_WIDTH = 50.0
LEG_DEPTH = 50.0
LEG_LENGTH = 800.0
bottom = s3d.at(s3d.box("Tray", TRAY_WIDTH, TRAY_DEPTH, WALL_THICKNESS), z=LEG_LENGTH)
back_wall = s3d.at(s3d.box("BackWall", TRAY_WIDTH, WALL_THICKNESS, TRAY_HEIGHT), y=TRAY_DEPTH / 2 - WALL_THICKNESS / 2, z=LEG_LENGTH + WALL_THICKNESS)
front_wall = s3d.at(s3d.box("FrontWall", TRAY_WIDTH, WALL_THICKNESS, TRAY_HEIGHT), y=-TRAY_DEPTH / 2 + WALL_THICKNESS / 2, z=LEG_LENGTH + WALL_THICKNESS)
left_wall = s3d.at(s3d.box("LeftWall", WALL_THICKNESS, TRAY_DEPTH - 2 * WALL_THICKNESS, TRAY_HEIGHT), x=-TRAY_WIDTH / 2 + WALL_THICKNESS / 2, z=LEG_LENGTH + WALL_THICKNESS)
right_wall = s3d.at(s3d.box("RightWall", WALL_THICKNESS, TRAY_DEPTH - 2 * WALL_THICKNESS, TRAY_HEIGHT), x=TRAY_WIDTH / 2 - WALL_THICKNESS / 2, z=LEG_LENGTH + WALL_THICKNESS)
s3d.join(bottom, back_wall, front_wall, left_wall, right_wall)
leg = s3d.at(s3d.extrude("Leg", s3d.rect(LEG_WIDTH, LEG_DEPTH), LEG_LENGTH), x=-TRAY_WIDTH / 2 + 50.0, y=-TRAY_DEPTH / 2 + 50.0, rz=45)
s3d.join(bottom, leg)