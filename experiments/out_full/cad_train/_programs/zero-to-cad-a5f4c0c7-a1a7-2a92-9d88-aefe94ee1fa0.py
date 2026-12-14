import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0
HEX_RADIUS = 5.0
CHAMFER_ANGLE = 30.0
LID_HOLE_DIAMETER = 3.0
LID_HOLE_CBORE_DIAMETER = 5.5
LID_HOLE_CBORE_DEPTH = 3.0
LID_HOLE_SPACING = 30.0

chamfer_dist = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
base_profile = s3d.poly([(-WIDTH / 2 + chamfer_dist, -DEPTH / 2), (WIDTH / 2 - chamfer_dist, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + chamfer_dist), (WIDTH / 2, DEPTH / 2 - chamfer_dist), (WIDTH / 2 - chamfer_dist, DEPTH / 2), (-WIDTH / 2 + chamfer_dist, DEPTH / 2), (-WIDTH / 2, DEPTH / 2 - chamfer_dist), (-WIDTH / 2, -DEPTH / 2 + chamfer_dist)])
base = s3d.extrude("base", base_profile, THICKNESS)
rib = s3d.at(s3d.box("rib", WIDTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)

hex_profile = s3d.polygon(6, HEX_RADIUS / 2)
hex_frames = [s3d.Frame((x, y, THICKNESS + RIB_HEIGHT)) for y in (-DEPTH / 2 + HEX_RADIUS, -DEPTH / 2 + HEX_RADIUS + HEX_RADIUS * math.sqrt(3), -DEPTH / 2 + HEX_RADIUS + 2 * HEX_RADIUS * math.sqrt(3), -DEPTH / 2 + HEX_RADIUS + 3 * HEX_RADIUS * math.sqrt(3), -DEPTH / 2 + HEX_RADIUS + 4 * HEX_RADIUS * math.sqrt(3)) for x in (-WIDTH / 2 + HEX_RADIUS, -WIDTH / 2 + HEX_RADIUS + 1.5 * HEX_RADIUS, -WIDTH / 2 + HEX_RADIUS + 3 * 1.5 * HEX_RADIUS, -WIDTH / 2 + HEX_RADIUS + 4 * 1.5 * HEX_RADIUS, -WIDTH / 2 + HEX_RADIUS + 5 * 1.5 * HEX_RADIUS, -WIDTH / 2 + HEX_RADIUS + 6 * 1.5 * HEX_RADIUS) if x <= WIDTH / 2 - HEX_RADIUS]
s3d.pocket(base, hex_profile, depth=THICKNESS, on=hex_frames)
s3d.hole(base, LID_HOLE_DIAMETER, cbore=(LID_HOLE_CBORE_DIAMETER, LID_HOLE_CBORE_DEPTH), on=[(-WIDTH / 2 + LID_HOLE_SPACING, 0, THICKNESS + RIB_HEIGHT), (WIDTH / 2 - LID_HOLE_SPACING, 0, THICKNESS + RIB_HEIGHT)])