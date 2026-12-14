import sand3d as s3d
import math
LEG_LENGTH = 70.0
LEG_WIDTH = 30.0
THICKNESS = 5.0
STAR_OUTER_RADIUS = 12.0
STAR_INNER_RADIUS = 5.0
CHAMFER_SIZE = 2.0
NUM_POINTS = 5
base = s3d.box("result", LEG_LENGTH, LEG_LENGTH, THICKNESS)
corner = s3d.at(s3d.box("corner", LEG_LENGTH - LEG_WIDTH, LEG_LENGTH - LEG_WIDTH, THICKNESS + 2 * THICKNESS), x=(LEG_LENGTH + LEG_WIDTH) / 2, y=(LEG_LENGTH + LEG_WIDTH) / 2, z=-THICKNESS)
s3d.cut(base, corner)
star = s3d.poly([(LEG_WIDTH / 2 + STAR_OUTER_RADIUS, LEG_WIDTH / 2), (LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.cos(math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.sin(math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.cos(2 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.sin(2 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.cos(3 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.sin(3 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.cos(4 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.sin(4 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.cos(5 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.sin(5 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.cos(6 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.sin(6 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.cos(7 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.sin(7 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.cos(8 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_OUTER_RADIUS * math.sin(8 * math.pi / NUM_POINTS)), (LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.cos(9 * math.pi / NUM_POINTS), LEG_WIDTH / 2 + STAR_INNER_RADIUS * math.sin(9 * math.pi / NUM_POINTS))])
star = s3d.extrude("star cutter", star, THICKNESS + 2 * THICKNESS)
star = s3d.at(star, z=-THICKNESS)
s3d.cut(base, star)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")