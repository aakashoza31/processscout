import sand3d as s3d

HALF_WIDTH = 50.0
BODY_DEPTH = 2.0 * HALF_WIDTH
BOSS_HEIGHT = 25.0
SIDE_HOLE_X = -27.34
SIDE_HOLE_Z = 25.35
SIDE_HOLE_RADIUS = 10.0
TOP_HOLE_X = 30.17
TOP_HOLE_Y = 0.0
TOP_HOLE_RADIUS = 6.05
BOSS_RADIUS = 15.68
BOSS_X = 0.0
BOSS_Y = 0.0
ELLIPSE_X = 15.72
ELLIPSE_Y = 29.04
ELLIPSE_MAJOR_RADIUS = 12.54
ELLIPSE_MINOR_RADIUS = 6.63
ELLIPSE_AXIS_X = -0.903
ELLIPSE_AXIS_Y = 0.429

part = s3d.box("Part", BODY_DEPTH, BODY_DEPTH, BODY_DEPTH)
boss = s3d.at(s3d.cylinder("CentralBoss", 2.0 * BOSS_RADIUS, BOSS_HEIGHT), x=BOSS_X, y=BOSS_Y, z=BODY_DEPTH)
ellipse = s3d.extrude("EllipseBoss", s3d.ellipse(2.0 * ELLIPSE_MAJOR_RADIUS, 2.0 * ELLIPSE_MINOR_RADIUS), BOSS_HEIGHT)
ellipse = s3d.at(ellipse, x=ELLIPSE_X, y=ELLIPSE_Y, z=BODY_DEPTH, rz=154.6)
s3d.join(part, boss, ellipse)
s3d.hole(part, 2.0 * TOP_HOLE_RADIUS, on=s3d.Frame((TOP_HOLE_X, TOP_HOLE_Y, 0)))
side_tool = s3d.at(s3d.cylinder("SideHoleTool", 2.0 * SIDE_HOLE_RADIUS, BODY_DEPTH + 2.0), rx=90.0, x=SIDE_HOLE_X, y=BODY_DEPTH / 2.0 + 1.0, z=HALF_WIDTH + SIDE_HOLE_Z)
s3d.cut(part, side_tool)