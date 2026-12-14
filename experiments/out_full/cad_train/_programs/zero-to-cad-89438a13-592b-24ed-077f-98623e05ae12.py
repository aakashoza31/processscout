import sand3d as s3d
import math

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
LENGTH = 60.0
CHAMFER_SIZE = 1.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 2.0
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
arc_radius = ((outer_radius - inner_radius) / 2) ** 2 / (2 * CHAMFER_SIZE) + CHAMFER_SIZE / 2
arc_center_z = LENGTH - CHAMFER_SIZE - (arc_radius - CHAMFER_SIZE)
start_angle = math.degrees(math.atan2(LENGTH - CHAMFER_SIZE - arc_center_z, (outer_radius - inner_radius) / 2))
profile = s3d.poly([(outer_radius, 0), (outer_radius, LENGTH - CHAMFER_SIZE), s3d.arc(center=((outer_radius + inner_radius) / 2, arc_center_z), r=arc_radius, start=start_angle, end=180-start_angle), (inner_radius, LENGTH - CHAMFER_SIZE), (inner_radius, 0)])
sleeve = s3d.revolve("Sleeve", profile)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, x=outer_radius, z=0)
s3d.hole(boss, HOLE_DIAMETER, on=(outer_radius, 0))
sleeve = s3d.join(sleeve, boss)
sleeve = s3d.transform(sleeve, x=-BOSS_RADIUS/2)
s3d.chamfer(sleeve, CHAMFER_SIZE, edges="top", angle=30)