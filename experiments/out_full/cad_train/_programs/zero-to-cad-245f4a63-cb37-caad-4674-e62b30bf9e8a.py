import sand3d as s3d
import math

CAP_OUTER_DIAMETER = 70
CAP_HEIGHT = 20
WALL_THICKNESS = 4
CENTRAL_HOLE_DIAMETER = 20
LUG_WIDTH = 12
LUG_HEIGHT = 8
LUG_THICKNESS = 6
LUG_OFFSET_ANGLE = 30
CHAMFER_SIZE = 1
SCREW_HEAD_DIAMETER = 12
SCREW_SHANK_DIAMETER = 6
SCREW_HEAD_DEPTH = 4

base = s3d.cylinder("cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, depth=CAP_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)

lug_center_radius = CAP_OUTER_DIAMETER / 2 - LUG_THICKNESS / 2
lug_a = s3d.box("lug", LUG_WIDTH, LUG_THICKNESS, CAP_HEIGHT)
lug_b = s3d.copy(lug_a)
lug_a = s3d.at(lug_a, x=lug_center_radius * math.cos(math.radians(LUG_OFFSET_ANGLE)), y=lug_center_radius * math.sin(math.radians(LUG_OFFSET_ANGLE)))
lug_b = s3d.at(lug_b, x=lug_center_radius * math.cos(math.radians(LUG_OFFSET_ANGLE)), y=-lug_center_radius * math.sin(math.radians(LUG_OFFSET_ANGLE)))
s3d.join(base, lug_a, lug_b)

pocket_profile = s3d.rect(LUG_WIDTH / 2, LUG_THICKNESS / 2)
pocket_a = s3d.extrude("lug clearance pocket", pocket_profile, LUG_HEIGHT + WALL_THICKNESS + CAP_HEIGHT)
pocket_b = s3d.copy(pocket_a)
pocket_a = s3d.at(pocket_a, x=lug_center_radius * math.cos(math.radians(LUG_OFFSET_ANGLE)), y=lug_center_radius * math.sin(math.radians(LUG_OFFSET_ANGLE)), z=CAP_HEIGHT - LUG_HEIGHT / 2)
pocket_b = s3d.at(pocket_b, x=lug_center_radius * math.cos(math.radians(LUG_OFFSET_ANGLE)), y=-lug_center_radius * math.sin(math.radians(LUG_OFFSET_ANGLE)), z=CAP_HEIGHT - LUG_HEIGHT / 2)
s3d.cut(base, pocket_a, pocket_b)
