import sand3d as s3d
import math

HUB_RADIUS = 20.0
HUB_HEIGHT = 12.0
BLADE_LENGTH = 30.0
BLADE_ROOT_WIDTH = 4.0
BLADE_TIP_WIDTH = 8.0
OVERLAP = 0.5
BLADE_THICKNESS = HUB_HEIGHT / 2.0 + OVERLAP
NUM_BLADES_PER_SIDE = 4
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 2.0
HOLE_RADIUS = HUB_RADIUS * 0.6
HOLE_ANGLE_OFFSET = 45.0
POCKET_WIDTH = 10.0
POCKET_LENGTH = 10.0
POCKET_DEPTH = 2.0
BLADE_ROOT_OFFSET = 0.5

impeller = s3d.cylinder("Impeller", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.chamfer(impeller, CHAMFER_SIZE, edges=["top", "bottom"], angle=30.0)
blade = s3d.extrude("Blade", s3d.poly([
    (0, -BLADE_ROOT_WIDTH / 2),
    (BLADE_LENGTH, -BLADE_TIP_WIDTH / 2),
    (BLADE_LENGTH, BLADE_TIP_WIDTH / 2),
    (0, BLADE_ROOT_WIDTH / 2),
]), HUB_HEIGHT)
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES_PER_SIDE, HUB_RADIUS - BLADE_ROOT_OFFSET))
s3d.join(impeller, blades)

s3d.hole(impeller, HOLE_DIAMETER, on=s3d.ring(4, HOLE_RADIUS, start=HOLE_ANGLE_OFFSET), depth=HUB_HEIGHT)
pocket = s3d.extrude("Pocket tool", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH)
pocket = s3d.at(pocket, x=0, y=0, z=HUB_HEIGHT - POCKET_DEPTH)
s3d.cut(impeller, pocket)