import sand3d as s3d
import math

WIDTH = 70.0
DEPTH = 50.0
HEIGHT = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
THREAD_HOLE_DIAMETER = 8.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_SPACING = 30.0
CLEARANCE_Y = -10.0

arc_angle = math.degrees(math.atan(4 / 7))
base_profile = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), s3d.arc(center=(0, DEPTH / 10), r=4 * WIDTH / 7, start=arc_angle, end=180-arc_angle)])
base = s3d.extrude("Base", base_profile, HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=30)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HEIGHT)
s3d.join(base, boss)
s3d.hole(base, THREAD_HOLE_DIAMETER, depth=HEIGHT + BOSS_HEIGHT)
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(3, 1, CLEARANCE_SPACING).move(y=CLEARANCE_Y), depth=HEIGHT + BOSS_HEIGHT)
