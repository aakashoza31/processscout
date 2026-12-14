import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 30.0
BOSS_DRAFT_ANGLE = -6.0
GROOVE_DIAMETER = 18.0
GROOVE_DEPTH = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
BLOCK_FILLET_RADIUS = 2.0
BOSS_CHAMFER = 1.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
s3d.fillet(base, BLOCK_FILLET_RADIUS, edges="bottom")
s3d.chamfer(base, BOSS_CHAMFER, edges="side")
boss = s3d.extrude("Boss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT, taper=BOSS_DRAFT_ANGLE, on=base.face("top"))
s3d.join(base, boss)
s3d.hole(base, GROOVE_DIAMETER, depth=GROOVE_DEPTH, on=base.face("top"))
px = BASE_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER / 2
py = BASE_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER / 2
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-px, -py), (-px, py), (px, -py), (px, py)])