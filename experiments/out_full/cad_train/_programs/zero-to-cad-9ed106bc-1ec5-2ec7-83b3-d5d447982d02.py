import sand3d as s3d

EXTRUSION_LENGTH = 80.0
WEB_THICKNESS = 10.0
WEB_HEIGHT = 40.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 12.0
CHAMFER_DISTANCE = 1.0
STAR_OUTER_RADIUS = 4.0
STAR_INNER_RADIUS = 2.0
STAR_SPACING = 15.0
NUM_STAR_HOLES = 5

part = s3d.extrude("Part", s3d.poly([(-WEB_THICKNESS / 2, 0), (WEB_THICKNESS / 2, 0), (WEB_THICKNESS / 2, WEB_HEIGHT), (FLANGE_WIDTH / 2, WEB_HEIGHT), (FLANGE_WIDTH / 2, WEB_HEIGHT + FLANGE_THICKNESS), (-FLANGE_WIDTH / 2, WEB_HEIGHT + FLANGE_THICKNESS), (-FLANGE_WIDTH / 2, WEB_HEIGHT), (-WEB_THICKNESS / 2, WEB_HEIGHT)]), EXTRUSION_LENGTH)
# Ten alternating star tips and valleys, specified around the origin.
STAR_POINTS = [(4,0),(1.62,1.18),(1.24,3.80),(-0.62,1.90),(-3.24,2.35),(-2,0),(-3.24,-2.35),(-0.62,-1.90),(1.24,-3.80),(1.62,-1.18)]
star_tool = s3d.extrude("Star tool", s3d.poly(STAR_POINTS), EXTRUSION_LENGTH)
star_tools = s3d.at(star_tool, on=s3d.grid(NUM_STAR_HOLES, 1, STAR_SPACING).move(y=WEB_HEIGHT + FLANGE_THICKNESS / 2))
part = s3d.cut(part, star_tools)
s3d.chamfer(part, CHAMFER_DISTANCE)